# Provenance and Local Adaptation

## Upstream

- Author: Emil Kowalski.
- Project: [emilkowalski/skills](https://github.com/emilkowalski/skills).
- Reviewed source: [`skills/gestures/SKILL.md` at `0f2e23b32bb1265e84cff8d3e75785fec953fb1b`](https://github.com/emilkowalski/skills/blob/0f2e23b32bb1265e84cff8d3e75785fec953fb1b/skills/gestures/SKILL.md).
- Reviewed file blob: `71fb5af14cf57ce9b052bfbf22dad8e4c71e3ac1`.
- Landing page: [AI for UI: Gestures](https://aiforui.dev/skills/gestures).
- Adapted: 2026-11-14.
- Upstream license: MIT. The original copyright and permission notice are preserved in [LICENSE](../LICENSE).

This is a locally maintained adaptation, not an unmodified upstream mirror. It is intentionally independent of any particular application, brand, repository, or UI architecture. The upstream author does not endorse the local changes.

## Changes from the Reviewed Version

1. Replaced the duration/bounce/velocity spring example with a physics-based spring that can carry release velocity; made the import source and cancellation boundary explicit.
2. Removed required sibling-skill paths and companion-skill assumptions. All local references resolve inside this skill directory.
3. Made library selection conditional on the existing project instead of prescribing Vaul as the default. Existing navigation and drag-and-drop infrastructure remain authoritative.
4. Added visible single-pointer and keyboard alternatives, focus/scroll checks, destructive-action boundaries, and honest device-verification requirements.
5. Added a stale-animation-completion guard and current-position-based release logic for interrupted gestures; a strong reverse flick can cancel dismissal.
6. Qualified the blanket keyframe prohibition: avoid endpoint resets during gestures, while recognizing that CSS animations can be controlled through the Web Animations API.
7. Kept the always-loaded skill concise; moved implementation details to a local reference.

## Validation Scope

The Motion example is illustrative and still requires integration checks on the target component, browser, and physical touch device. This import has not been TypeScript-compiled or runtime-tested: the authoring environment blocked the compiler before execution. No compiler or runtime-test pass is claimed. Validate the example against the consuming project's installed library versions before reuse; even a successful typecheck would not establish complete touch-device behavior.
