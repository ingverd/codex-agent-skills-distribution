---
name: update-model
description: Update Codex defaults across main chats, coordinator-created child chats, and subagents. Apply an explicit target or check and upgrade the selected model family during an authorized update. Find and reconcile conflicting default settings and persist the preference without requiring the user to name files. Does not migrate an application's OpenAI API integration.
---

# Update Model

An explicit `$update-model` invocation or a request to update Codex model defaults authorizes updating defaults for new main chats, coordinator-created child chats, and subagents. A diagnosis or version check alone is read-only. Run the release check during the authorized invocation. Do not create a background monitor, schedule, test chat, or inference request.

Preserve the model the user named. Keep reasoning efforts, service tiers, providers, permissions, and unrelated settings unless a verified incompatibility requires a directly related adjustment. A separate explicit user choice of another model remains an exception.

## Resolve the target

Use the installed `openai-docs` skill to search and fetch current official documentation for the exact model or family named by the user. Resolve a display name such as "Sol 6.2" to its documented concrete model identifier. Check the destination host's exposed model capabilities and supported reasoning efforts; a cached catalog alone does not prove account access.

An explicitly requested concrete target wins for this invocation. An explicitly requested family selects that family. With no target, read the selected default from durable Codex configuration and the standing user preference, and determine its family from official documentation. Do not infer the family from the current chat, a parent chat, or a historical Issue. If the durable sources conflict about the intended family, report the conflict before writing.

For a family update, choose the newest generally available, non-preview successor in the selected family only when the destination host currently offers that exact ID to the user's account or workspace. Compare documented release order, not arbitrary slug strings. If the evidence is stale or unavailable, the newer release is not offered, or the offered version is current or older, keep the saved default and report the reason. Do not silently switch families or downgrade. A verified newer successor is applied during this invocation without a second confirmation.

## Discover the effective defaults

Resolve the actual `CODEX_HOME`, falling back to `~/.codex`; do not hardcode a username. Read the applicable instructions and discover these surfaces:

- User `config.toml`: top-level `model` and `agents.default_subagent_model`.
- Profile configuration layers and agent-role files referenced by the active configuration; include default roles and profiles that would otherwise select an older ordinary model.
- Global `AGENTS.md`: the user's standing model preference for main chats, coordinator children, and subagents.
- User-owned coordination skills and launch templates, especially `task-coordinator` and `restart-chat`, for operative overrides of the ordinary default.
- Project-local configuration overrides in the current project and saved projects discovered through `list_projects`, when available. Read only the relevant configuration/instructions rather than searching project contents or chat histories wholesale. If a project cannot be inspected, report that coverage gap.

Distinguish current default settings from historical Issue examples, transcripts, caches, fixtures, API application code, and a deliberately requested model exception. Change conflicting operative defaults; do not replace every model string indiscriminately. An older version in a historical handoff is not an instruction to keep using it.

`models.new_thread` is a managed-default table in `requirements.toml`, not a user `config.toml` setting. Inspect effective managed defaults when exposed, but do not create or weaken administrator requirements to override them. Report a managed conflict that prevents the requested result.

## Apply and persist

Prepare exact, reviewable edits and local backups before writing. Keep backups and scratch files inside the current workspace's `work/` directory. Validate that the live files have not changed since preparation. Follow the sandbox's normal escalation path for user-level files outside writable roots; the invocation already supplies task authorization.

Set both user-level keys to the resolved target, adding `agents.default_subagent_model` under `[agents]` if absent. Update conflicting profile and role defaults and relevant project overrides through permitted file controls, following each repository's instructions. Keep the existing effort when the host supports it; otherwise choose the closest supported effort that preserves the workload and explain the adjustment. A provider, endpoint, or capability incompatibility that cannot be resolved within this default-setting task is a blocker, not permission for an API migration.

Update or create one model-preference section in global `AGENTS.md`, preserving unrelated instructions. Keep its same-family update rule consistent with the selected family whenever the default changes. Record the resolved concrete identifier and the following standing user preference:

> Use the selected model by default for main chats, separate child chats created or invoked by coordinators, and all subagents. This user request names and authorizes that exact model through permitted model controls. Older Issues, handoffs, skill examples, and the parent's selected model must not silently restore an older default. A separate explicit user model choice takes precedence. Preserve the reasoning effort unless the task calls for changing it.

Keep that section as the durable source of the user's selected default; update it on each invocation rather than appending conflicting preferences. Make coordinator instructions honor this preference before applying their generic family-selection rules. If a coordination skill already honors it, leave that skill unchanged. Do not require redundant confirmation or a ritual phrase before an ordinary child launch. Runtime tool schemas and account availability still apply.

## Verify and report

Parse every changed TOML file, re-read the saved keys and model-preference section, and compare against the intended edits. Recheck the inspected profiles, role files, and launch surfaces for conflicting operative defaults. Use an available authoritative configuration/settings readback to verify the effective configuration when possible. Do not create a test chat or inference request just to check defaults.

If some surfaces are blocked, finish independent permitted updates and name the specific unresolved surface. Never claim "everywhere" while known conflicts remain. Distinguish saved configuration from proven runtime application, and state any necessary reload when current authoritative product guidance establishes it.

Give a short result naming the concrete model, the updated scopes, any remaining conflict, and whether reasoning changed. Existing running chats, in-flight subagents, and saved automations with explicit model choices keep their current settings. Do not message, interrupt, or relaunch them under this defaults-only invocation. If the user additionally requests switching identified existing chats or automations, use their native tools, preserve identity and other settings, and verify readback; do not edit internal state databases.
