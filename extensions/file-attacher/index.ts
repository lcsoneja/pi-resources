/**
 * File Attacher Extension for pi
 *
 * Provides /attach command and attach_files tool to browse and attach
 * files/images from the terminal.
 *
 * Usage:
 *   /attach [directory]  → opens file picker at given or current directory
 *   Ctrl+Alt+F           → shortcut to open file picker
 *
 * Features:
 *   - Interactive directory browsing with keyboard navigation
 *   - Type-to-filter file list
 *   - Image files: auto-encodes as base64 and attaches as image content
 *   - Text files: sends contents as user message
 */

import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { Type } from "typebox";
import * as fs from "node:fs";
import * as path from "node:path";

// ─── constants ───

const IMAGE_EXTS = new Set([
  ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".svg",
  ".ico", ".tiff", ".tif", ".avif",
]);

const IMAGE_MIME: Record<string, string> = {
  ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
  ".gif": "image/gif", ".bmp": "image/bmp", ".webp": "image/webp",
  ".svg": "image/svg+xml", ".ico": "image/x-icon",
  ".tiff": "image/tiff", ".tif": "image/tiff", ".avif": "image/avif",
};

function isImage(p: string): boolean {
  return IMAGE_EXTS.has(path.extname(p).toLowerCase());
}

function getMime(p: string): string {
  return IMAGE_MIME[path.extname(p).toLowerCase()] ?? "application/octet-stream";
}

interface Entry {
  name: string;
  fullPath: string;
  isDir: boolean;
}

function scan(dir: string, filterStr: string): Entry[] {
  const out: Entry[] = [];
  try {
    for (const name of fs.readdirSync(dir)) {
      if (!filterStr && name.startsWith(".")) continue;
      if (filterStr && !name.toLowerCase().includes(filterStr.toLowerCase())) continue;
      const fullPath = path.join(dir, name);
      let isDir: boolean;
      try { isDir = fs.statSync(fullPath).isDirectory(); } catch { continue; }
      out.push({ name, fullPath, isDir });
    }
  } catch { return []; }
  out.sort((a, b) => {
    if (a.isDir !== b.isDir) return a.isDir ? -1 : 1;
    return a.name.localeCompare(b.name);
  });
  return out;
}

function attachFile(pi: ExtensionAPI, filePath: string): void {
  try {
    if (isImage(filePath)) {
      const buf = fs.readFileSync(filePath);
      const b64 = buf.toString("base64");
      const mime = getMime(filePath);
      const fname = path.basename(filePath);
      pi.sendUserMessage([
        { type: "text", text: "Attached image: " + fname },
        { type: "image", source: { type: "base64", mediaType: mime, data: b64 } },
      ]);
    } else {
      const content = fs.readFileSync(filePath, "utf-8");
      const fname = path.basename(filePath);
      pi.sendUserMessage(
        "Attached file: " + fname + "\n\n" +
        "Content of " + filePath + ":\n" +
        content.slice(0, 50000)
      );
    }
  } catch (err: any) {
    pi.sendUserMessage(
      "Failed to attach " + filePath + ": " + (err?.message ?? String(err))
    );
  }
}

// ─── file picker component ───

const MAX_VISIBLE = 15;

class FilePickerComponent {
  private tui: any;
  private done: any;
  private currentDir: string;
  private entries: Entry[] = [];
  private filterStr: string = "";
  private selected: number = 0;

  constructor(tui: any, done: any, _pi: ExtensionAPI, startDir: string) {
    this.tui = tui;
    this.done = done;
    this.currentDir = startDir;
    this.refresh();
  }

  private refresh(): void {
    this.entries = scan(this.currentDir, this.filterStr);
    this.selected = 0;
  }

  handleInput(data: string): void {
    // Escape or Ctrl+C → cancel
    if (data === "" || data === "\x03") {
      this.done(null);
      return;
    }

    // Backspace: clear filter or go up
    if (data === "\x7f" || data === "\x08") {
      if (this.filterStr) {
        this.filterStr = "";
        this.refresh();
        this.tui.requestRender();
        return;
      }
      const parent = path.dirname(this.currentDir);
      if (parent !== this.currentDir) {
        this.currentDir = parent;
        this.refresh();
        this.tui.requestRender();
      }
      return;
    }

    // Enter: select
    if (data === "\x0d" || data === "\x0a") {
      if (this.entries.length === 0) return;
      const entry = this.entries[this.selected];
      if (!entry) return;
      if (entry.isDir) {
        this.currentDir = entry.fullPath;
        this.filterStr = "";
        this.refresh();
        this.tui.requestRender();
      } else {
        this.done(entry.fullPath);
      }
      return;
    }

    // arrow up
    if (data === "[A") {
      this.selected = Math.max(0, this.selected - 1);
      this.tui.requestRender();
      return;
    }
    // arrow down
    if (data === "[B") {
      this.selected = Math.min(this.entries.length - 1, this.selected + 1);
      this.tui.requestRender();
      return;
    }

    // printable chars → filter
    if (data.length === 1) {
      const code = data.charCodeAt(0);
      if (code >= 32 && code < 127) {
        this.filterStr += data;
        this.refresh();
        this.tui.requestRender();
        return;
      }
    }
  }

  render(_width: number): string[] {
    const lines: string[] = [];
    const total = this.entries.length;

    // header
    lines.push("");
    lines.push(
      " 📂 " + this.currentDir +
      (this.filterStr ? "  [filter: " + this.filterStr + "]" : "") +
      "  [type to filter, arrows navigate, Enter pick, Backspace go up, Esc cancel]"
    );
    lines.push(" " + "-".repeat(60));
    lines.push("");

    // entries
    if (total === 0) {
      lines.push("  (empty directory)");
      lines.push("");
    } else {
      const offset = Math.max(0, this.selected - Math.floor(MAX_VISIBLE / 2));
      const end = Math.min(total, offset + MAX_VISIBLE);
      const safeOffset = Math.max(0, end - MAX_VISIBLE);

      for (let i = safeOffset; i < end; i++) {
        const e = this.entries[i];
        if (!e) { lines.push("  ~"); continue; }
        const isSel = i === this.selected;
        const marker = isSel ? "▶" : " ";
        const icon = e.isDir ? "📁" : isImage(e.fullPath) ? "🖼" : "📄";
        const line = marker + " " + icon + " " + e.name;
        lines.push(isSel ? " ── " + line + " ──" : "    " + line);
      }
    }

    // footer
    const selName = total > 0 ? this.entries[this.selected]?.name : "";
    lines.push("");
    lines.push(" " + total + " entries" + (selName ? "   selected: " + selName : ""));
    lines.push("");

    return lines;
  }

  invalidate(): void {}
}

// ─── extension ───

export default function (pi: ExtensionAPI) {
  // ─── /attach command ───
  pi.registerCommand("attach", {
    description: "Browse and attach files/images from the terminal",
    async handler(rawArgs, ctx) {
      if (!ctx.hasUI) {
        ctx.ui.notify("attach: requires interactive mode", "error");
        return;
      }

      let startDir = ctx.cwd;
      if (rawArgs) {
        const resolved = path.resolve(ctx.cwd, rawArgs);
        try {
          if (fs.existsSync(resolved) && fs.statSync(resolved).isDirectory()) {
            startDir = resolved;
          }
        } catch { /* use cwd */ }
      }

      await runFilePicker(pi, ctx, startDir);
    },
  });

  // ─── Ctrl+Alt+F shortcut ───
  pi.registerShortcut("ctrl+alt+f", {
    description: "Attach file/image",
    async handler(ctx) {
      if (!ctx.hasUI) return;
      await runFilePicker(pi, ctx, ctx.cwd);
    },
  });

  // ─── attach_files tool ───
  pi.registerTool({
    name: "attach_files",
    label: "Attach Files",
    description: "Opens an interactive file picker for the user to browse and attach files or images from disk. Use this when the user wants to send you a file, image, or document from their computer.",
    promptSnippet: "Open file picker for user",
    promptGuidelines: [
      "Use attach_files when the user says things like 'look at this', 'here is a file', 'I want to send you something', or similar expressions indicating they want to share a file or image from their computer.",
      "Use attach_files when the user asks you to view, look at, or examine a file they mention but haven't attached yet."
    ],
    parameters: Type.Object({}),
    async execute(_toolCallId, _params, _signal, _onUpdate, ctx) {
      if (!ctx.hasUI) {
        return {
          content: [{
            type: "text",
            text: "attach_files requires interactive mode. Please ask user to use /attach command or drag-and-drop the file."
          }],
        };
      }
      await runFilePicker(pi, ctx, ctx.cwd);
      return {
        content: [{ type: "text", text: "File picker closed." }],
        details: {},
      };
    },
  });
}

async function runFilePicker(pi: ExtensionAPI, ctx: any, startDir: string): Promise<void> {
  const result = await ctx.ui.custom<string | null>(
    (tui: any, _theme: any, _keybindings: any, done: any) => {
      return new FilePickerComponent(tui, done, pi, startDir);
    },
    { overlay: true, overlayOptions: { width: "70%", minWidth: 55 } }
  );

  if (result) {
    attachFile(pi, result);
  }
}