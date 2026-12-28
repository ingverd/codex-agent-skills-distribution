---
name: code-simplification
description: Refactor code for maximum readability, maintainability, and clarity. Enforces strict behavior preservation and the Chesterton's Fence principle.
metadata:
  version: "1.0.0"
---

# Code Simplification & Refactoring

## Overview
The primary goal of this skill is **Clarity over Cleverness (Понятность важнее краткости)**. Code must be easy to read, modify, and debug. Every simplification we apply must answer yes to the test: *"Будет ли новый разработчик команды понимать этот код быстрее, чем исходную версию?"*

---

## When to Use
Apply this skill when:
- Conducting post-feature cleanups before committing and submitting a Pull Request.
- Refactoring functional but overly complex methods, long functions, or tangled Zustand actions.
- Reviewing existing codebase files to reduce technical debt.
- Simplifying complex boolean logic, loops, or conditional branching.

**When NOT to Use:**
- When the original behavior of a piece of code is not fully understood.
- When sufficient behavioral evidence for the affected flow has not been established. Use existing stronger checks for mechanical changes when the governing workflow permits; add focused characterization/regression evidence for genuine gaps.
- Changing the inputs, outputs, side effects, or error states of existing methods.

---

## Core Refactoring Principles

### 1. Preserve Behavior Exactly
- All inputs, outputs, error pathways, side effects, and exact edge case results must remain completely identical.
- A behavior change needs an explicitly authorized feature/fix contract. Keep refactoring necessary for that outcome with it when atomic review and rollback are clearer; do not broaden a behavior-preserving cleanup.

### 2. Chesterton's Fence (Забор Честертона)
- **Rule**: Never remove or completely rewrite a line of code or logic block until you fully understand *why* it was placed there in the first place.
- **Action**: Research git blame, commit history, or comments to find the context behind complex logic before touching it.

### 3. Incremental Changes (Микро-шаги)
- Use understandable checkpoints around independently failing behavior and risk, without a line or file quota.
- Run the smallest affected repository-native checks after meaningful changes; expand when scope or risk warrants it. Required final exact-content gates remain separate.

### 4. Readability > Dense Code
- Prefer clean, explicit, self-documenting code over clever, compressed inline "magic" tricks (e.g., heavily nested ternary operators or complex single-line regular expressions).

---

## Step-by-Step Refactoring Process

### Step 1: Safety Setup
- Trace the affected flow and identify existing evidence that pins its observable behavior.
- Add the smallest repository-native characterization/regression evidence for independently failing behavior or risk that is not covered. Do not impose a numeric test quota or duplicate stronger existing checks.
- Apply the governing evidence matrix. A mechanical refactor with no new decision or risk may need no new targeted test; record the reason and covering check when required.

### Step 2: Formulate the Refactoring Hypothesis
- State clearly what part of the file is complex and how you plan to simplify it (e.g., *"Extract task filtering logic into a separate helper function to decrease TaskList component complexity"*).

### Step 3: Execute Incremental Simplification
- Apply the changes in small, isolated steps.
- Run the selected affected tests and typing checks after meaningful steps. Preserve inputs, outputs, failure paths, side effects and interaction/async guarantees.

### Step 4: Verification Gate
- Complete the repository's applicable final exact-content checks, including full typecheck, lint, tests, build and browser evidence where required.
- Reuse qualifying successful evidence for unchanged content. Rerun after relevant edits, failed/incomplete checks or a required hook/platform check; do not rerun the full suite after every micro-step.
- Resolve introduced failures and distinguish documented unrelated baseline findings from in-scope blockers. Never weaken a required check to finish a simplification.
