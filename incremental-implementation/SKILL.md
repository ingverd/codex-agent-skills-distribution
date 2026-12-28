---
name: incremental-implementation
description: Implement cohesive changes through verifiable checkpoints when uncertainty or interacting behavior makes one-pass delivery risky.
---

# Incremental Implementation

## Overview

Build in thin vertical slices — implement one piece, test it, verify it, then expand. Avoid implementing an entire feature in one pass. Each increment should leave the system in a working, testable state. This is the execution discipline that makes large features manageable.

Increments are development checkpoints, not mandatory separate Issues, PRs or
delivered outcomes. Keep a coherent approved outcome together. Split delivery
only when each part is independently useful, reviewable, testable and revertible
on its target base and the split reduces total complexity. Types, mocks, stubs
or scaffolding without a current consumer are not independent deliveries.

## When to Use

- Implementing any multi-file change
- Building a new feature from a task breakdown
- Refactoring existing code
- When interacting behavior or uncertainty makes a focused checkpoint useful

**When NOT to use:** Single-file, single-function changes where the scope is already minimal.

## The Increment Cycle

```
┌──────────────────────────────────────┐
│                                      │
│   Implement ──→ Test ──→ Verify ──┐  │
│       ▲                           │  │
│       └───── Commit ◄─────────────┘  │
│              │                       │
│              ▼                       │
│          Next slice                  │
│                                      │
└──────────────────────────────────────┘
```

For each slice:

1. **Implement** the smallest complete piece of functionality
2. **Test** — run the smallest affected repository-native checks selected by behavior and risk; use regression/TDD for changed behavior and add tests only for genuine evidence gaps
3. **Verify** — confirm the checkpoint with the selected evidence; expand checks when scope or risk warrants it
4. **Commit** -- save your progress with a descriptive message (see `git-workflow-and-versioning` for atomic commit guidance)
5. **Move to the next slice** — carry forward, don't restart

## Slicing Strategies

### Vertical Slices (Preferred)

Build one complete path through the stack:

```
Slice 1: Create a task (DB + API + basic UI)
    → Tests pass, user can create a task via the UI

Slice 2: List tasks (query + API + UI)
    → Tests pass, user can see their tasks

Slice 3: Edit a task (update + API + UI)
    → Tests pass, user can modify tasks

Slice 4: Delete a task (delete + API + UI + confirmation)
    → Tests pass, full CRUD complete
```

Each slice delivers working end-to-end functionality.

### Contract-First Slicing

When backend and frontend need to develop in parallel, these may be internal checkpoints in one delivery:

```
Slice 0: Define the API contract (types, interfaces, OpenAPI spec)
Slice 1a: Implement backend against the contract + API tests
Slice 1b: Implement frontend against mock data matching the contract
Slice 2: Integrate and test end-to-end
```

### Risk-First Slicing

Tackle the riskiest or most uncertain piece first:

```
Slice 1: Prove the WebSocket connection works (highest risk)
Slice 2: Build real-time task updates on the proven connection
Slice 3: Add offline support and reconnection
```

If Slice 1 fails, you discover it before investing in Slices 2 and 3.

## Implementation Rules

### Rule 0: Simplicity First

Use `ponytail` after tracing the approved contract and affected flow. Prefer
existing code, native capabilities and installed dependencies before new
machinery. Judge the smallest complete solution by maintenance and failure
surface, not line or file counts. Use `ponytail-review` for the bounded
complexity pass when the governing workflow requires it.

### Rule 0.5: Scope Discipline

Touch only what the task requires.

Do NOT:
- "Clean up" code adjacent to your change
- Refactor imports in files you're not modifying
- Remove comments you don't fully understand
- Add features not in the spec because they "seem useful"
- Modernize syntax in files you're only reading

If you notice something worth improving outside your task scope, note it — don't fix it:

```
NOTICED BUT NOT TOUCHING:
- src/utils/format.ts has an unused import (unrelated to this task)
- The auth middleware could use better error messages (separate task)
→ Want me to create tasks for these?
```

### Rule 1: One cohesive outcome at a time

Keep unrelated cleanup separate. A component, necessary refactor and build
configuration may belong in one change when all are required for the same
approved outcome. Choose commits around understandable review and rollback
boundaries; do not split by file type or layer merely to make smaller diffs.

### Rule 2: Keep It Compilable

Keep completed checkpoints working and testable. Use focused checks while developing, including an expected temporary Red failure during regression/TDD. Complete all applicable final gates before delivery; do not require an unchanged full build and suite after every internal step.

### Rule 3: Feature Flags for Incomplete Features

Use a feature flag only when the approved rollout needs one and an existing mechanism fits:

```typescript
// Feature flag for work-in-progress
const ENABLE_TASK_SHARING = process.env.FEATURE_TASK_SHARING === 'true';

if (ENABLE_TASK_SHARING) {
  // New sharing UI
}
```

A feature flag does not make scaffolding an independently useful delivery or authorize an incomplete merge. Preserve the approved delivery and rollout contract.

### Rule 4: Safe Defaults

New code should default to safe, conservative behavior:

```typescript
// Safe: disabled by default, opt-in
export function createTask(data: TaskInput, options?: { notify?: boolean }) {
  const shouldNotify = options?.notify ?? false;
  // ...
}
```

### Rule 5: Rollback-Friendly

Each increment should be independently revertable:

- Additive changes (new files, new functions) are easy to revert
- Modifications to existing code should be minimal and focused
- Database migrations should have corresponding rollback migrations
- Keep a replacement atomic with its necessary consumers and tests when that gives the safest working rollback unit

## Working with Agents

When directing an agent to implement incrementally:

```
"Let's implement Task 3 from the plan.

Start with just the database schema change and the API endpoint.
Don't touch the UI yet — we'll do that in the next increment.

After implementing, run the focused checks for the changed behavior.
Preserve the repository's required final exact-content gates for delivery."
```

Be explicit about what's in scope and what's NOT in scope for each increment.

## Increment Checklist

After each meaningful checkpoint, verify:

- [ ] It advances the same approved outcome without unrelated scope
- [ ] Selected affected checks pass; any new behavioral risk has sufficient regression evidence
- [ ] Relevant build, typing, lint or runtime checks run when the checkpoint can affect them
- [ ] The changed behavior works as specified
- [ ] Progress is committed at a useful review/rollback boundary

Reuse qualifying successful evidence for unchanged content. Rerun after
relevant edits, failures, incomplete checks or required hooks/platform checks.
Repository final exact-content gates remain mandatory and separate.

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "I'll test it all at the end" | Bugs compound. A bug in Slice 1 makes Slices 2-5 wrong. Test each slice. |
| "It's faster to do it all at once" | It *feels* faster until something breaks and you can't find which of 500 changed lines caused it. |
| "Every checkpoint needs its own PR" | Split delivery only for independently useful outcomes that reduce total complexity. Commits and handoffs also have a cost. |
| "A flag makes this partial delivery acceptable" | A flag must serve an approved rollout; it does not replace a complete deliverable. |
| "This cleanup is nearby" | Include refactoring necessary for the approved outcome; leave unrelated cleanup to its own scope. |
| "Let me run the build command again just to be sure" | After a successful run, repeating the same command adds nothing unless the code has changed since. Run it again after subsequent edits, not as reassurance. |

## Red Flags

- Accumulating unverified behavior or unresolved assumptions without a useful checkpoint
- Multiple unrelated changes in a single increment
- "Let me just quickly add this too" scope expansion
- Skipping the test/verify step to move faster
- Build or tests broken between increments
- Large uncommitted changes accumulating
- Building abstractions before the third use case demands it
- Touching files outside the task scope "while I'm here"
- Creating new utility files for one-time operations
- Running the same build/test command twice in a row without any intervening code change

## Verification

After completing all increments for a task:

- [ ] Meaningful checkpoints received sufficient affected checks and useful commits
- [ ] Applicable final exact-content gates pass on the required revision
- [ ] Required build and runtime evidence is complete
- [ ] The feature works end-to-end as specified
- [ ] Task changes are committed; unrelated pre-existing work is preserved
