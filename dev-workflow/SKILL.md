---
name: dev-workflow
description: Implement approved changes through contract review, proportional evidence, isolated work, code review, and verified delivery. Follow the current repository's execution and publication rules.
metadata:
  version: "1.2.3"
---

# Development workflow

Use this workflow for approved features, bug fixes, behavior changes and refactoring. Read the current repository instructions and governing task before changing files. They define authority, required skills, evidence, branch/worktree ownership and delivery requirements.

Standalone documentation, administrative work and disposable design exploration follow their applicable repository procedures. This skill does not authorize implementation, architecture changes, external operations or a merge.

## 1. Understand the change

- Read the complete task, governing contracts, dependencies, acceptance criteria and validation requirements.
- Trace the affected source flow and existing consumers. Resolve material ambiguity before changing the affected behavior.
- Identify the current repository's implementation entry point and any project-specific companion instructions. Read them before the stage they govern.
- For UI work, find and read `frontend-ui-engineering`; inspect the actual component patterns, tokens and runtime before choosing an implementation.

When a stage requires another skill, find it in the available skill catalog and read its instructions. A name in this document does not load or install it. If it is unavailable, report its exact name and pause the dependent stage; continue independent authorized work.

## 2. Prepare an isolated workspace

Follow the repository's branch, worktree, bootstrap and environment rules. Preserve unrelated edits and protected checkouts. Capture the actual base and current state when the governing workflow requires it; do not infer that a clean new checkout preserves unfinished work.

## 3. Select evidence before implementation

Apply the repository's evidence rules to observable behavior and risk. Reuse stronger existing checks where they cover the outcome; record the selection when required.

For a bug fix or changed behavior that needs regression evidence, find and read `test-driven-development` and follow its Red/Green/Refactor workflow. Use the existing runner and nearest stable public boundary. A static, type-only, documentation or visual-only change may use existing evidence when the governing rules permit; do not manufacture a failing test to fill a stage.

## 4. Implement the approved outcome

- Find and read `ponytail` in `full` mode before production implementation. Trace the problem first, then reuse existing code, the standard library, native capabilities or an installed dependency before adding custom machinery.
- Write the smallest complete implementation that preserves the approved behavior and safeguards. Keep speculative features and adjacent cleanup out of scope.
- For UI work, reuse compatible components and recipes. Follow the repository's catalog, design-selection, accessibility and integration requirements.
- A material contract change follows the project's decision process before affected implementation continues.

## 5. Review and refactor

Review the cumulative change for correctness, readability, architecture, security and performance. Preserve any required independent review and its model/host evidence under the governing workflow.

Find and read `ponytail-review` for a bounded complexity pass over the diff. Apply only justified cuts that preserve behavior and evidence. `ponytail-audit` remains a separate owner-invoked audit. Run selected affected checks after meaningful changes; expand only when scope or risk warrants it.

## 6. Verify final content

- Complete the repository's required checks on the exact content they must cover, including applicable build, integration, browser, security and platform checks outside ordinary hooks.
- For browser UI/runtime behavior, find and read `browser-testing-with-devtools` and verify the affected flow in a real browser. If an unexpected error occurs, find and read `debugging-and-error-recovery` before repairing it.
- Reuse qualifying successful evidence for unchanged content. Rerun after relevant changes, failed or incomplete checks, or a required hook/platform step.
- Resolve in-scope failures. Report unrelated baseline findings with their evidence; neither a passing subset nor an unrelated failure changes the contract's required gates.

## 7. Commit and hand off

Find and read `conventional-commits` when preparing commits; apply the repository's adopted format and scope rules. Inspect the exact staged diff and publish only authorized content through ordinary hooks.

Use the current repository's PR timing, title, language, body, task references and closing-link rules. An early documentation Draft is not completed implementation. Prefer structured body arguments or a temporary Markdown file when the shell could reinterpret multiline content.

Before claiming completion, verify the published identity and all applicable delivery obligations. Summarize the outcome, validation and the revisions it covers, remaining limitations and the next required action. Update documentation through the project's current process and retain evidence needed for review or continuation.
