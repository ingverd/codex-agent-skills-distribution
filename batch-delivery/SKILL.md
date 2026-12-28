---
name: batch-delivery
description: Assemble reviewed feature PRs into a temporary integration branch, verify the combined result, and prepare one delivery PR. Use for an explicitly requested batch or a batch check required by an adopted project workflow. Does not schedule work or grant merge authority.
---

# Batch delivery

Deliver a selected set of completed tasks together while preserving their individual PRs, task identities and review evidence. Use the project's existing GitHub records and native Git/Codex tools.

## Check the project policy first

Read the current repository instructions, coordination procedure and applicable delivery/CI/versioning contracts at the revision governing this work. Resolve the actual default branch and live merge settings.

The procedure below requires a project policy that permits temporary batch branches, retargeting source PRs, feature squash merges and an ordinary final merge. A one-off authorization covers only its named batch. Installing or invoking this skill does not adopt that policy, authorize repository-setting changes, launch another task or grant merge authority.

If the policy is absent or conflicts with the requested method, inspect candidates read-only and identify the exact planning changes needed. Prepare planning artifacts only within the user's request. Do not retarget or merge PRs under a conflicting policy. Do not silently substitute a final squash, which would collapse the task commits in default-branch history.

Find and read `task-coordinator` in the available skill catalog before cross-chat handoffs or post-merge coordination. If it is unavailable, report the missing skill and pause those dependent steps; continue independent authorized preparation. Do not duplicate its message routing or cleanup procedures.

## Enter or resume a batch

An explicit owner request can start preparation. A project's adopted workflow may also require a batch check when the coordinator session starts or resumes. Apply the project's session boundary: another prompt, greeting or executor report within the active session does not start a new session. The coordinator owns this routing rule; this skill does not create a startup hook, heartbeat or schedule. Session startup supplies no additional merge permission.

If the adopted project policy treats the owner's direct command to assemble a batch as permission to deliver it, carry that permission through source inclusion, full validation, the final merge, and target-environment acceptance. Keep the exact scope and source revisions in the existing records. Resolve routine integration problems within scope and revalidate changed source heads. Keep each project's exact merge, deployment and review guards.

Look for an existing batch branch or PR before creating one. Apply the project's delivery period and timezone when it has a cadence. Continue an unfinished batch instead of creating a duplicate; a failed attempt is not a completed delivery. Repeated messages do not start another batch. If the period already has a completed batch, respect the project's rule for a separate urgent delivery.

When a session-entry check finds an existing batch, verify its actual composition against the source PR heads, source merge commits and ancestry of the current delivery. If the project uses chat title cues, reconcile each verified Issue chat under the project's rules, including the status of target acceptance and any pending owner request. Use the native title control, then read back each updated title. Keep this within the existing batch check.

Existing branch/PR identity is the shared record across computers. A preflight search alone is not an atomic lock. Re-read state immediately before a write; if another coordinator created or changed the batch, reconcile with that batch instead of overwriting it.

If no PR is eligible, report the relevant blockers concisely. Create no empty batch or batch chat. Do not add status files, a batch registry, new labels or periodic messages to keep the process alive.

## Name the delivery

Follow the project's adopted branch and PR naming policy, including its adoption boundary. Installing this skill does not activate a proposed repository rule. When names include a date or sequence, use the policy's timezone, allocation and collision rules with existing refs and native PR records. Add no counter file, registry, parser or CI change.

Keep an unfinished delivery's identity across date changes. Apply the project's grandfathering rule to chains begun before adoption, including their later final PRs. Do not rename an active chain to apply the new format.

Use the adopted title and body formats. Preserve the package's highest release intent, including any breaking marker and footer. Include urgency, the complete task/source-PR mapping and SHAs in the delivery record; apply the project's title-identity and closing-link rules.

## Keep a batch in its own chat when requested

When the owner has requested a separate batch chat, use one chat per actual nonempty batch, not one per calendar day. After read-only policy and eligibility checks identify a permitted batch, find its existing chat by exact branch/PR identity and verified handover; a date or similar title is insufficient. Reuse its confirmed restart successor when applicable. No eligible work or an unresolved policy prerequisite means no empty branch or automatic status-only chat.

For a new batch, use the native task-creation workflow in `task-coordinator` before branch creation or integration writes. This is a delivery-coordination role for the selected package, not an executor implementing several Issues. Inspect the actual project, preserve protected primary checkouts, and give the chat an explicit project/batch title. Carry the original human request authorizing the batch chat and applicable work messages with their sources, exact parent `threadId`/host and return route, selected Issues/PRs and source SHAs, contracts, intended branch, captured base commit, existing environment and pending choices. Do not invent a new executable Issue just to name this chat or treat chat creation as authority to launch Issues, expand the package, retarget or merge PRs.

The batch chat owns branch creation, assembly, detailed validation and delivery follow-through within the existing authority. Finish the native creation/bootstrap handshake and give the parent its stable chat link. Keep one writer: the parent does not assemble the same batch in parallel. If creation or bootstrap has an ambiguous result, reconcile the actual chat before retrying or assembling elsewhere. An existing batch chat follows this procedure without creating another child for itself. An already-created branch without a chat is handed over with exact state before more integration writes.

In the batch chat, keep a concise current summary of the branch/PR and base/head, included Issues and source PRs, what is selected versus already integrated or held, validation results and the content they cover, blockers, and next action or owner decision. Update it when its own work or an incoming event changes those facts. GitHub remains authoritative for contracts, composition, SHAs and delivery evidence; the chat is their readable summary. Do not open the final PR early merely to host status, create a second registry/status file, or add periodic polling or monitoring.

Use the authorized return route for the chat link, coordination-relevant blockers, required decisions and verified completion. Report readiness for an owner merge only when the adopted policy requires that separate action. Keep detailed logs and routine composition/check updates in the batch chat. Repeated coordinator startup checks route to the unfinished batch rather than launching another assembly. Follow the project's ownership and cadence rules for any existing startup hook; creating a batch chat does not transfer that hook or add a trigger. Keep the batch chat available until required exact-commit post-merge checks and follow-through are accepted, then use the existing `task-coordinator` completion procedure.

## Select the contents

Include only PRs belonging to authorized tasks whose implementation, required review, applicable local/browser checks and GitHub checks are complete. Ready-for-review status alone is insufficient. Resolve blocking feedback and required owner choices, including design selection, before inclusion.

A prerequisite must already be satisfied, unless the governing contract permits its joint atomic delivery. Putting a planning prerequisite in the same batch does not satisfy a requirement to merge it before implementation. Keep unrelated or unfinished work out of the package. A planning PR that unblocks work or an urgent fix may take its separately authorized delivery path.

For each candidate, verify its Issue/outcome, governing contract, original base, exact head SHA and applicable check/review evidence. Account for all contents inherited from a stacked branch. Record the selected PR-to-Issue mapping and source SHAs in the existing batch/Issue records required by the project, without creating a second specification or tracking file.

Freeze the source SHAs for this batch. A changed source head requires reconciliation and affected revalidation before it can be merged. A passing check for an older head is not approval of the new one. Defer a selected PR only under the project's selection authority and update the recorded contents; otherwise report the changed composition for a decision. Do not silently drop it from the package.

## Assemble and verify

Create the temporary batch branch from the then-current green remote default-branch commit in an agent-owned worktree. Follow the repository's isolation, bootstrap and Git procedures; keep the user-owned primary checkout read-only. The feature branches may have started from an earlier default-branch commit.

Retarget the selected source PRs to the batch branch only when authorized. Recheck the resulting diff and required checks against the actual new base. In particular, ensure base-branch filters do not silently remove a required check. Do not rely on approvals of content that changed during integration.

Squash each authorized source PR into the batch through the native merge operation, using an expected-head guard where supported and verifying the resulting state. Preserve one identifiable commit per source PR. Resolve conflicts with the responsible executor and review any changed behavior. Do not bypass protections or merge permissions.

After assembly, corrections and review, run the project's complete required local test matrix on the clean final batch branch before declaring it ready for its final merge. Earlier feature checks, changed-file tests, smoke and a critical E2E subset do not prove the complete combination. When the project or owner requires local Docker, every required test family must run there, including separately configured emulator, browser, offline or consent suites; a helper named full-unit may cover only Vitest. Inspect the actual runner commands/configs and disclose existing platform skips or an unconfigured story-interaction runner instead of reporting them as passed. A missing required Docker capability blocks readiness; a host run is not a substitute. Record the checked head/base, commands, runtime versions and results in the existing delivery evidence. Apply the project's invalidation rule after head or base changes. Reuse a successful exact-final-content portion only when its governing policy permits it, without another unchanged run merely for handoff. Keep applicable lint, typecheck, build, browser/visual and independent-review requirements.

Open the final batch PR against its approved default-branch base once its contents are assembled. Keeping a delivery PR open throughout assembly can trigger extra checks on every update. Its description identifies the included tasks, source PRs/SHAs, validation and any pending checks or authorized acceptance work. Put each completed Issue's `Closes #...` link in this final default-branch PR; intermediate source PRs use the project's non-closing references.

Preserve the highest applicable release intent of the included changes in the final PR/merge metadata, including breaking changes. A version producer reading first-parent history may not inspect the feature commits even though they remain reachable.

## Keep delivery checks and handoffs lean

- Give the delivery executor the complete authorized sequence. Where the project permits, use one dispatcher grant for the serial local checks. Keep the required acceptance, actual start, terminal result, cleanup, and release with their existing owners. Relay a result when it changes the next action. Use native completion notifications where available. Skip recap-only acknowledgments, repeated status reads, and coordinator approval for each already authorized step.
- Resolve integration findings and complete the required review before expensive final checks. Count a qualifying pre-push run as the required check it performed. Retest after a content change only as the governing invalidation rules require. A handoff or a new chat does not invalidate evidence.
- Use the project's normal runner and let it reach its native result. When the project treats memory pressure and swap as telemetry, use its adopted failure criteria. Let a run continue through yellow memory pressure and paging. Handle an OOM kill, disk exhaustion, or another concrete failure through the existing stop and recovery procedure. Avoid adding a wrapper that cancels tests on resource readings alone.
- Preserve the first failure or interruption. Before a retry, establish a changed precondition or use the smallest check that can distinguish concrete explanations. Resume with the phases that need new evidence. Keep unrelated diagnosis outside the delivery's critical path.

## Deliver and finish

Recheck the final head, base, required checks and applicable merge authority. A changed default branch requires updating the package and repeating affected validation. If authorized, use an ordinary merge for the batch PR so the individual task commits remain in history. Record and verify the actual resulting default-branch SHA.

Verify the required CI on that exact resulting commit and any applicable staging/acceptance checks. A source PR merged into the batch is not a completed delivery. Continue required repair or cleanup through the project's existing protocols; do not archive executors merely because their intermediate PRs say Merged.

For an ambiguous write result, use authoritative readback before any retry. Without safe settlement or provider-supported idempotency evidence, stop that write and report what remains unknown.

Use a fresh batch branch from the current green default branch for the next delivery. Do not force-reset a shared long-lived branch or delete worktrees as incidental cleanup.
