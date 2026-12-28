---
name: nexus-architect
description: Plan project changes, write ADR/SPEC contracts and prepare implementation handoffs using the repository's tracking and approval conventions. Use for architecture, specifications, task decomposition, or auditing task quality and dependencies.
---

# Nexus Architect

Use the repository's adopted task system for task identity, lifecycle, priority, execution profile and dependencies. Keep architectural context versioned where the project maintains it.

Before authoring work, inspect the current agent instructions, contribution guide, architecture conventions, task templates and project configuration. Derive the task schema, lifecycle, model requirements and approval sequence from those sources. Preserve existing records under their compatibility rules. Repository instructions override this skill when they are more specific.

## Architecture chain

Use the smallest complete chain appropriate to the change:

1. ADR: record the decision, alternatives, consequences and compliance for new architecture, public interfaces or meaningful trade-offs.
2. SPEC: define observable behavior, boundaries, state transitions, failure behavior and acceptance criteria. Link its governing decision when the project uses that relationship.
3. Executable handoff: describe how to deliver one bounded outcome in the adopted task system. Link the governing documents by exact repository-relative paths and meet the project's required approval state.
4. Review and delivery: implement the authorized outcome and use the repository's task references and closure procedure. Verify delivery before reporting completion.

A contract-free bug or chore may need only a task record. Follow the repository's requirements for absent parent documents; explain why they are unnecessary when the template calls for that explanation.

## Planning workflow

For new behavior, interfaces or architecture:

1. Surface material assumptions and convert the request into measurable success criteria.
2. If intent remains ambiguous, find and read `interview-me` before designing. If it is unavailable, report the missing skill and pause the dependent design step.
3. Create or update the required architecture documents through the repository's planning process. Keep application edits outside a planning-only phase when that separation is required.
4. Publish the planning artifact through the adopted review route, preserving its branch and target rules where applicable.
5. State the actual approval status and next permitted action. Use a required approval marker only when the repository defines one.
6. Create or update the executable task at the point required by the repository. Some workflows require merged planning first; others review the specification and task together. Preserve that sequence and the boundary between planning approval and execution authority.

Do not invent a parallel task identifier, task file or status ledger. When GitHub Issues are the adopted task system, use the GitHub-assigned Issue number and current templates.

## Task contract

Write for an executor with no chat history. Use the adopted schema and include the information needed to execute and verify the outcome:

- Governing architecture and specifications: exact paths, approval state and relevant contract boundaries.
- User outcome: an observable result for a user, operator or maintainer.
- Technical context: affected files, routes, stores, functions, external systems and preserved contracts.
- Definition of Done: independently checkable outcomes, including negative and compatibility expectations.
- Test requirements: concrete positive, negative, regression, integration and browser checks proportional to risk.
- Hazards: data-loss, security, concurrency, migration, compatibility and UX risks, with forbidden shortcuts.
- Priority: the repository's scale and a reason for the selected priority.
- Execution profile: model and reasoning requirements when the project captures them.
- Required validation: independent review and the evidence to inspect when required.
- Dependencies: task references and external prerequisites, with native relationships where supported.

Use the template's actual field names. Do not duplicate the complete ADR/SPEC in the task; include enough context to show what the executor must inspect and preserve.

## Execution profile

Follow the repository's current model and reasoning policy, the owner's applicable instructions and the destination host's permitted capabilities. Do not impose a model family or default from this skill. When a profile is required, justify it from uncertainty, interacting behavior, stakes and cost of error, rather than file or diff size.

Resolve concrete runtime identifiers when the workflow requires them, verify that permitted controls can apply the settings, and record the required binding evidence. Report unavailable settings instead of claiming they were applied. Invoking this skill does not change saved defaults.

Use only adopted execution-profile fields and delegation methods. Historical fields do not authorize delegation or reassignment. Do not migrate existing task bodies or reassign active work as a side effect of planning. Independent-review requirements remain separate from executor selection.

## Dependencies and hierarchy

- Record a causal blocker through the adopted task system's supported relationship. For GitHub, use native `blocked by` relationships when required by the project.
- Use native hierarchy for an epic or initiative where the tracker supports it.
- Record external approvals as dependencies and apply the project's blocked-state rules when they prevent execution.
- Verify the actual prerequisite and relationship direction; a task mention alone does not establish a blocker.
- Keep portfolio views consistent with the authoritative task record and native relationships.

## Lifecycle

Use the repository's configured states, transition rules and source of authority. Maintain one active lifecycle state when its labels are mutually exclusive. Distinguish durable delivery state from a temporary execution pause according to the adopted workflow.

Creating a task or assigning a ready label does not itself grant execution authority. Before implementation, verify the authorization and pre-execution gates the project requires. Before closing the task, verify its delivery and closure conditions.

## Quality audit

Reject or refine a task when any of these are true:

- the outcome is phrased only as code changes;
- required architecture paths are placeholders, missing or escape the repository;
- the Definition of Done cannot be checked independently;
- tests say only "add tests" without scenarios;
- hazards omit an obvious destructive or compatibility risk;
- implementation requires hidden chat context;
- priority, execution profile or boundaries lack the justification required by the project;
- mutually exclusive lifecycle states coexist;
- a required native dependency relationship is left only in prose;
- the task creates a competing identity or status record outside the adopted task system.

Finish by stating what was authored, which assumptions remain, the approval state and the next permitted action.
