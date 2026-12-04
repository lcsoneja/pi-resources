import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { isToolCallEventType } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  // Block dangerous bash commands
  pi.on("tool_call", async (event, ctx) => {
    if (isToolCallEventType("bash", event)) {
      const cmd = event.input.command;
      const dangerPatterns = [
        { pattern: /rm\s+-rf\s+(~|\/|\.\s|\/\s|\*)/, msg: "Recursive delete on system/home path" },
        { pattern: /(>|>>)\s*\/dev\/(sd|nvme|mmc)/, msg: "Writing directly to block device" },
        { pattern: /mkfs|dd\s+if=/, msg: "Filesystem destructive operation" },
        { pattern: /chmod\s+777\s+/, msg: "Overly permissive file permissions" },
        { pattern: /curl.*\|\s*bash/, msg: "Piping curl to bash (remote code execution)" },
        { pattern: /sudo\s+(rm|shutdown|reboot|init|poweroff)/, msg: "Dangerous sudo command" },
        { pattern: /(wget|curl).*--output\s*=\s*\/dev\//, msg: "Writing to system device" },
      ];

      for (const { pattern, msg } of dangerPatterns) {
        if (pattern.test(cmd)) {
          const ok = await ctx.ui.confirm(
            "⚠️ Security Warning",
            `Dangerous command detected: ${msg}\n\nCommand: ${cmd.slice(0, 200)}\n\nAllow?`,
          );
          if (!ok) {
            return { block: true, reason: `Blocked by security guard: ${msg}` };
          }
        }
      }
    }
  });

  // Block writes to sensitive files
  pi.on("tool_call", async (event, ctx) => {
    if (isToolCallEventType("write", event) || isToolCallEventType("edit", event)) {
      const path = event.input.path?.toLowerCase() || "";
      const sensitiveFiles = [
        ".env", ".env.local", ".env.production",
        "credentials.json", "credentials.yaml",
        "id_rsa", "id_ed25519", "private.key",
        ".npmrc", ".netrc",
      ];

      for (const file of sensitiveFiles) {
        if (path.endsWith(file)) {
          const ok = await ctx.ui.confirm(
            "🔐 Sensitive File",
            `This file may contain secrets: ${event.input.path}\n\nAllow write?`,
          );
          if (!ok) {
            return { block: true, reason: `Blocked write to sensitive file: ${event.input.path}` };
          }
        }
      }
    }
  });

  // Notify on startup
  pi.on("session_start", async (_event, ctx) => {
    ctx.ui.notify("🔒 Security guard active — dangerous commands will be intercepted", "info");
  });
}