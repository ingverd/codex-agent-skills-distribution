# Opening prompt for the successor

Adapt this template to the actual conversation. Replace placeholders with verified values, omit irrelevant sections, and label missing or stale information. Keep enough context to continue; link detailed history and authoritative contracts. This packet is a handover snapshot, not a replacement task specification.

```markdown
You are the successor to <exact predecessor title>.
Predecessor: <threadId>, host <hostId>, <accessible task reference>.
Restart requested by the user: <non-sensitive instruction and source>.
Project placement: <verified project ID and host, or confirmed projectless>.
Naming: base title <full title>, continuation number <number>,
expected successor title <explicit full title>.

Initially perform bootstrap and read-only reconciliation only. Do not launch
work, send business instructions, change automations, or archive either task.
Return the acceptance described below and wait for the predecessor's explicit
takeover message. Reading this packet must not recursively run restart-chat.

## Role and current outcome
<What you own, what collaborators own, current priority, relevant preferences.>
<Project identity, applicable instructions and skills, environment and access.>

## Authority and durable decisions
<Original owner instructions with source references; exact scope and limits.>
<Issue/ADR/SPEC or other authoritative sources to read before affected actions.>
<Decisions and their reasons; unresolved choices; approval questions still open.>

## Unfinished work and expected reports
| Task / Issue / PR | Exact task ID and host | Last known state and evidence | Waiting for / next action |
| --- | --- | --- | --- |
| <actual work> | <verified recipient> | <fact, time/source, or unknown> | <event and who acts> |

## Executor continuation (omit for a coordinator without execution work)
<Same exact assignment/Issue, original owner launch and its recorded contract;
current lifecycle/blockers, existing PR and base/head.>
<Host, absolute worktree path, branch and HEAD; staged edits, unstaged edits,
required untracked files/artifacts and unrelated user changes to preserve.>
<Current implementation stage, next concrete action, validation commands/results
and the revision or working state they covered; stale or unknown evidence.>
<Parent task ID/host/title and return-report instruction with source, or no parent.
Parent replacement-address acknowledgment and takeover status, if applicable.>
Use the original worktree only after independently verifying its state and
execution access. Load its instructions and explicitly target that path in every
repository command/edit; the new task's default directory is not the worktree.

## Obligations that must survive
<Follow-through such as post-merge CI, promised reports and user questions.>
<Existing automation IDs, target, timing, enabled state and notification policy.>
<Session-scoped hooks: verified host/source/handler and native definition/trust,
filters and native session binding, transfer status, existing daily-completion
evidence and any startup obligation deferred until takeover. Omit if none.>
<Source-owned operations, runtime handles, worktree/branch and artifact paths;
access verified or still unresolved. Do not restart or terminate them blindly.>

## Do not repeat
<Already-launched work, completed actions, accepted decisions, rejected
approaches and why, reports already acted on, results awaiting user action.>

## Immediate continuation
<The next authorized action or event to wait for; completion criteria.>
<Known gaps and precise source locations to consult if needed.>

## Acceptance
Read applicable instructions and verify essential access. In your final reply,
identify your role, unfinished work, expected events and next actions; name
any missing context or inaccessible resource. State whether you are ready
for takeover. Confirm the actual project membership and title against the packet;
a project reference in this prompt is not proof. A generic acknowledgment is insufficient.
If you are an executor, also state the verified worktree/branch/HEAD, local-change
categories, validation freshness, exact assignment and parent report destination
(or no parent). Read the executor-continuation reference in restart-chat.
If session-scoped hooks apply, read the session-hook transfer reference in
restart-chat. Remain bootstrap-only even if startup context asks for work.
Before archival, acknowledge the verified successor binding and whether the
missed startup obligation is pending or already satisfied, with existing evidence.
After explicit takeover, perform a pending obligation within its original
authority and completion rules. For daily obligations, skip work already
completed for the same due date; other hooks retain their own cadence.
After takeover, preserve the existing authority and observation limits.
If a critical gap appears, report it; do not recreate missing permission.
```
