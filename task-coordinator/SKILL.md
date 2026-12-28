---
name: task-coordinator
description: Coordinate separate Codex tasks as a parent or execute a delegated task as a child. Use for launching or resuming user-authorized tasks across chats, returning results, handing off selected prototypes, adjusting executor settings, and verifying post-merge delivery. Does not replace in-task subagents or authorize new task scope.
---

# Task coordinator

The parent owns the overall outcome, dependencies and delivery follow-through. Each child owns its assigned execution, evidence and direct conversation with the user. Use the existing task contract and native Codex/GitHub tools; do not create a parallel task ledger, scheduler or delegation framework.

Read repository instructions and any linked coordination, task and UI procedures first. This skill cannot waive project rules, tool restrictions or permission boundaries. Installing a personal skill does not adopt proposed repository rules.

When the adopted project workflow requires a batch check at coordinator session startup or resume, find and read `batch-delivery` in the available skill catalog and use it once at that boundary. If it is unavailable, report the exact missing skill and pause the batch check while continuing independent authorized coordination. Further messages in the active session do not trigger another startup check. The project policy owns the delivery period and merge authority. When the owner requests a separate batch chat, use its batch-chat handoff for detailed assembly and status; keep the parent at coordination level and do not assemble the same package in parallel.

## Parent: dispatch

1. Resolve the user's exact requested work, relevant contract and dependencies. Follow the repository's assignment boundary and preserve the child's exact task identity. Separate chats are user-visible tasks; bounded assistance within the current task uses subagents instead. Create a separate chat only when the user requested separate-task creation or delegation of the identified work. An agent-created chat or scheduler wakeup is not execution authority.
2. Find and reuse an existing matching task before creating a duplicate. Read enough context to identify it; do not resume unrelated tasks. For a new project task, inspect `list_projects` and follow its repository/environment rules. User-owned primary checkouts remain protected by project instructions.
3. Reassess the executor model and reasoning as described below. If a selected prototype exists, complete [prototype handoff](references/prototype-handoff.md).
4. Send a self-contained dispatch with the exact Issue/contract link, the original non-sensitive owner instruction and its source task, relevant coordination links, stable parent `threadId`/`hostId`, and instructions to use this skill in the child role. Link the skill's accessible location if it is not discoverable there. Do not restate the Issue's outcome or DoD. Extra context may explain dependencies or point to evidence, never silently add requirements.
5. Include the return contract: the child explicitly sends its result or a coordination-relevant blocker to the parent, asks the user its own questions directly, and identifies any temporary processes still running. Identify an approved prototype by its selected version, not by a vague name such as "the latest design".
6. Resolve required creation/setup acknowledgements without inventing IDs. A pending `clientThreadId` is not a usable `threadId`. Once the stable ID is available, perform the tool-mandated initial post-create progress wait/handshake even if creation immediately returned a ready ID; prefer an immediate bounded `wait_threads` snapshot (`timeoutMs: 0`) when that satisfies the tool contract. Then release the parent to independent work or finish its turn.

## No child monitoring by default

After that mandatory initial post-create handshake, do not call `wait_threads` again, periodically read the child, ask for progress, or create a monitoring automation. The initial tool-required acknowledgement is the only default exception; it does not establish ongoing observation. Wait for an explicit incoming child message. A final answer within a separate task is not automatically a delivered message to its parent.

Exceptions are scoped to the user's instruction: observe a named child, or enable a one-time silence check such as four hours after launch. A discussed possible timeout is not permission to schedule it. Use the native automation mechanism if a delayed wakeup is actually authorized. At that check, first determine whether a child response already arrived; if so, do not probe it unnecessarily. A silence check never authorizes a duplicate launch or automatic recovery. Do not emit routine unchanged-status notifications.

Explicitly required GitHub CI verification after merge is part of delivery and does not grant ongoing access to child progress.

## Child: execute, ask and report

- Read the live contract and governing instructions independently. Preserve the original owner instruction and source IDs for the project's normal launch record. A relay that lacks a real owner instruction cannot supply missing authority. Do not treat a parent summary as a replacement specification or assent to an undisplayed change.
- Execute the assigned work and required validation in its own authorized environment. Routine implementation choices remain with the child.
- Ask the user questions about this task directly in the child chat. Check existing decisions first. Persist answers through the project's existing mechanism; do not ask the parent to repeat the question to the user. The parent asks the user about cross-task priorities and overall scope.
- Send the parent a short notice only when a blocker, required user decision, reasoning difficulty or other meaningful event affects coordination. State which step is paused and where the user can answer; do not make the parent decide on the user's behalf. Continue independent authorized work when possible.
- Use `send_message_to_thread` explicitly for the return message. Include your stable task ID, exact Issue, outcome achieved, PR/artifact links, evidence, remaining blocker or user action, and the next step. Add remaining temporary-process handles or say none remain. Keep detailed logs in the child; link evidence instead of copying its entire history.
- A sent result is not proof of acceptance, merge or CI success. Do not archive yourself or delete an approved visual reference before the applicable handoff/retention conditions are met.

## Parent: receive and reconcile

When a handoff, owner message, or observation already within scope shows that a role has taken on work or approval outside its remit, intervene at that point. Stop the out-of-scope step and return the matter to the responsible role through the existing coordination channel. Verify that the extra approval or assignment was removed wherever it was recorded in the queue, handoff, or instructions. Keep independent authorized work, including tests already running, with its executor.

An incoming result permits reading its linked evidence and relevant child context. Check the actual Issue/PR state and DoD; "done" or an idle task does not establish completion. Return in-scope deficiencies to the same child. Do not acknowledge every progress message with a new prompt: avoid message loops and unsolicited resumptions.

Start a dependent child only when its prerequisite is actually satisfied and the user authorized that exact work. A PR awaiting merge does not satisfy a merged-code dependency. Keep durable dependencies and decisions in the existing project system. Give the user a concise overview of completed work, active work, blockers and concrete decisions needed.

## Executor model and reasoning

Apply an explicit model choice for this launch first, then the user's current durable concrete default. Use a generic family rule only when no applicable concrete choice exists. Ignore historical model IDs in Issues and handoffs as defaults. Updating the saved default belongs to `update-model`; launching a child uses the current saved preference.

Treat the Issue profile as an initial assessment, not a timeless choice. Evaluate current implementation state, uncertainty, reasoning difficulty, cost of error and available models. Verify availability on the destination host and current authoritative capability information when comparing unfamiliar/new models. Newer does not automatically mean better. Use the smallest sufficient profile for the observed work; do not raise it solely because an Issue or diff is large.

The coordinator may raise model and/or reasoning when concrete evidence suggests it will help, without a repeated owner approval ritual. Evidence comes from a child's difficulty report, a user message or explicitly authorized observation; this permission does not enable monitoring. First distinguish reasoning difficulty from missing access, an unresolved dependency or a contradictory contract. A stronger model does not fix those prerequisites or waive checks.

Preserve the same child task and completed work. Record a concise reason and the effective settings in the existing Issue comment/handoff, without silently rewriting a captured Issue body. Follow project policy for authorized runtime overrides; if the project still binds the model to the captured contract, reconcile that policy before changing it. Review model requirements remain separate and unchanged.

Inspect current tool schemas. `create_thread` supports `model` and `thinking`, but currently permits a model override only when an applicable explicit user instruction names that specific model, including an applicable standing preference. An omitted model uses the configured default. Broad coordinator discretion does not remove this restriction. Do not launch on an arbitrary model as a trick to bypass it. `send_message_to_thread` supports setting model/thinking for continuation of an existing Codex task; omitted overrides preserve its settings. If a selected pair cannot be applied through permitted tools, report the concrete limitation instead of claiming it was applied.

Do not assume a model change stops an in-flight operation. Let the child establish a safe continuation point; uncertain external mutations retain their ordinary readback/idempotency guards.

## Parent: after merge

1. On the user's merge confirmation, verify the actual final PR merge, its target and resulting default-branch commit. A planning/corrective or intermediate merge may require execution to continue, not closure. This workflow does not authorize the parent to merge a PR.
2. **Verify GitHub quality gates on the exact resulting default-branch commit.** PR or synthetic-merge green checks are not substitutes for required default-branch/push checks. Follow the repository's full-versus-documentation gate policy. Pending, missing, cancelled, skipped-required or failed checks do not count as success. If the default branch advanced, distinguish the task's merged commit evidence from any separately required current-default-branch verdict.
3. Continue the required CI supervision until a conclusive result. Use a native thread wakeup when delayed follow-through is needed; do not claim to keep checking after ending the turn without a scheduled continuation. Notify on meaningful completion/failure or required user action. This is CI supervision, not permission to poll the child chat.
4. If gates fail, report the concrete failure and arrange bounded diagnosis with the child. Do not waive checks, blindly rerun mutations, reopen a closed Issue or invent corrective execution authority. Apply the project's normal correction workflow. Keep overall completion and archival pending until required checks pass and post-merge obligations are satisfied.
5. Stop only temporary processes demonstrably owned by the child and no longer required. Prefer native managed-session handles. For an OS process verify host, PID, creation time and purpose before stopping it; never kill all processes by name/port or rely on a stale PID. If only the child can control it, send a narrow cleanup request and wait for its explicit report, without starting general monitoring. Shared/product services are not temporary child resources.
6. Verify process cleanup, then archive the completed child with `set_thread_archived`. Archival alone does not stop processes or active work. Worktree removal follows the repository's separate cleanup rules and remains outside this skill. Keep the parent open when other assigned work remains.
