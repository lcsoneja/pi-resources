import { createRequire } from "node:module";
import * as os from "node:os";
import * as path from "node:path";
import { pathToFileURL } from "node:url";
import { isToolCallEventType } from "@earendil-works/pi-coding-agent";
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

type Registration = { dispose(): void };
type RequiredExtensionApi = {
	registerRequiredChildExtensions(input: {
		sessionId: string;
		extensions: Array<{ id: string; path: string }>;
	}): Registration;
};

const REGISTRY_KEY = "__piGlobalSubagentCapacityRegistrations";
const agentDir = path.resolve(process.env.PI_CODING_AGENT_DIR?.trim() || path.join(os.homedir(), ".pi", "agent"));
const registrarExtensionPath = path.join(agentDir, "extensions", "global-subagent-capacity.ts");
const childExtensionPath = path.join(agentDir, "global-subagent-capacity-child.ts");
const subagentsManifestPath = path.join(agentDir, "npm", "node_modules", "pi-subagents", "package.json");

function getRegistrations(): Map<string, Registration> {
	const globalState = globalThis as unknown as Record<string, unknown>;
	const existing = globalState[REGISTRY_KEY];
	if (existing instanceof Map) return existing as Map<string, Registration>;
	const registrations = new Map<string, Registration>();
	globalState[REGISTRY_KEY] = registrations;
	return registrations;
}

async function getRegistrationFunction(): Promise<RequiredExtensionApi["registerRequiredChildExtensions"]> {
	const packageRequire = createRequire(subagentsManifestPath);
	const apiPath = packageRequire.resolve("pi-subagents/required-child-extensions");
	const api = (await import(pathToFileURL(apiPath).href)) as RequiredExtensionApi;
	return api.registerRequiredChildExtensions;
}

export default function (extensionApi: ExtensionAPI) {
	let sessionId: string | undefined;
	let registration: Registration | undefined;
	let initializationError: string | undefined = "session startup has not registered the child gate";
	const registrations = getRegistrations();

	extensionApi.on("session_start", async (_event, context) => {
		const nextSessionId = context.sessionManager.getSessionId();
		if (!nextSessionId) throw new Error("Cannot register the global child gate without a Pi session ID.");

		if (sessionId && sessionId !== nextSessionId && registrations.get(sessionId) === registration) {
			registration?.dispose();
			registrations.delete(sessionId);
		}
		sessionId = nextSessionId;
		registration?.dispose();
		registrations.delete(nextSessionId);
		registration = undefined;
		initializationError = "required child gate registration is in progress";

		try {
			const registerRequiredChildExtensions = await getRegistrationFunction();
			registration = registerRequiredChildExtensions({
				sessionId: nextSessionId,
				extensions: [
					{ id: "global-subagent-capacity-registrar", path: registrarExtensionPath },
					{ id: "global-subagent-capacity-gate", path: childExtensionPath },
				],
			});
			registrations.set(nextSessionId, registration);
			initializationError = undefined;
		} catch (error) {
			initializationError = error instanceof Error ? error.message : String(error);
			console.error(`[global-subagent-capacity] Failed to register the required child gate: ${initializationError}`);
			throw error;
		}
	});

	extensionApi.on("tool_call", (event) => {
		if (!isToolCallEventType("subagent", event) || registration) return;
		return {
			block: true,
			reason: `Global child capacity is unavailable: ${initializationError ?? "required gate registration failed"}`,
		};
	});

	extensionApi.on("session_shutdown", () => {
		if (sessionId && registrations.get(sessionId) === registration) {
			registration?.dispose();
			registrations.delete(sessionId);
		}
		registration = undefined;
		sessionId = undefined;
	});
}