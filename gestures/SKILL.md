---
name: gestures
slug: gestures
version: 1.0.0
description: "Use when building or fixing touch and pointer gestures. Implement responsive drag, swipe, dismissal, and hold interactions with accessible alternatives."
---

# Gesture-Driven UI

## When to Use

Use for drag, swipe, fling, swipe-to-dismiss, snap points, hold interactions, or a gesture that lags, jumps on release, or cannot be interrupted. This skill refines an authorized interaction; it does not authorize new product behavior, dependencies, or a navigation redesign.

## Core Rules

1. **Reuse the project's interaction infrastructure.** Inspect its components, motion library, drag-and-drop system, tokens, and accessibility conventions first. Prefer an appropriate existing component to hand-rolling a sheet. Do not install a new library, duplicate a reorder system, or change the navigation model just because an example uses one.
2. **Separate tracking from release.** During tracking, map the element directly to the pointer with motion values or direct `transform` writes. Do not add a spring, CSS transition, or React state update to every pointer move. Apply resistance only beyond a boundary.
3. **Preserve release intent.** Consider current position, signed release velocity, direction, and snap points together. A short fast closing flick can dismiss; a strong opening flick should not be overridden by a stale distance threshold. Tune thresholds to the component, not as universal constants.
4. **Choose a velocity-aware release.** For Motion, use a physics-based spring (`stiffness`, `damping`, `mass`, `velocity`) when carrying release velocity. Do not combine a duration-based spring (`duration`/`bounce`) with an expectation that `velocity` will be honored. For CSS-only components, preserve the library's interruption and dismissal behavior instead of imposing a second animation engine.
5. **Make interruption and cancellation correct.** Stop the previous release animation when the user grabs the element; continue from its current position. Guard completion callbacks so a stopped closing animation cannot dismiss a reopened element. Handle pointer cancellation, unmount, and nested interactive content through the existing gesture system. Do not equate all CSS keyframes with an inherently uninterruptible platform.
6. **Keep gestures optional and usable.** Provide an equivalent visible click/tap and keyboard-operable action; a gesture must not be the sole way to perform a necessary action. Keep focus behavior, scrolling, and cancellation intact. Reduced motion preserves direct tracking but removes release bounce, long momentum, and decorative motion. A destructive gesture needs the product's normal confirmation or undo policy.
7. **Verify the interaction, not just the animation.** Exercise interruption, scroll conflicts, pointer cancellation, nested controls, keyboard alternatives, reduced motion, and a real touch device. A desktop drag or compiled example alone does not prove a gesture is ready to ship.

## Implementation Notes

- Use one position value; derive overlays and other coupled values from it.
- Write `transform` on the moving element. Avoid inherited parent CSS variables that restyle a large subtree on every frame.
- `dragMomentum={false}` is appropriate when custom release logic owns the spring. Do not run both release mechanisms.
- For vertical custom dragging, `touch-action: pan-x` allows native horizontal panning and reserves vertical movement for the gesture. Scope this to a handle if the rest of the content must scroll vertically. For horizontal dragging, use the converse `pan-y` policy. Preserve pinch zoom when required by the product; test nested scroll and browser behavior.
- Prefer the existing library's pointer capture and cancellation. With native Pointer Events, capture the active pointer and clean up on `pointerup`, `pointercancel`, and lost capture. Distinguish cancellation from a completed destructive action.
- Aim for comfortable touch targets, commonly 44 by 44 CSS pixels; enlarge a small handle's hit area without obscuring neighboring controls.
- Gate hover-only effects with `@media (hover: hover) and (pointer: fine)`.
- Keep enter, drag, and dismiss directions spatially coherent. Explicit buttons should not inherit a playful drag-release bounce.
- For hold progress, use linear time progress and a quick, non-destructive cancellation. Do not make holding the only accessible confirmation mechanism.

## References

- [Implementation guidance and a self-contained Motion example](references/implementation.md): use when writing or reviewing a gesture.
- [Upstream provenance and adaptation notes](references/provenance.md): origin, license, and the changes made to this standalone version.

No companion skills are required. The example uses Motion, but the interaction principles also apply to other libraries and native Pointer Events. Read the project's existing performance and accessibility guidance when available.

## Verification Checklist

- [ ] Tracking has no artificial lag; boundary resistance is intentional.
- [ ] Slow releases, short fast flicks, and opposite-direction releases behave correctly.
- [ ] Grabbing a closing element starts from its current position; stale completion cannot dismiss it later.
- [ ] Scrolling, nested controls, pointer cancellation, and unmount are safe.
- [ ] The equivalent button works with keyboard and pointer; applicable focus behavior is preserved.
- [ ] Reduced motion removes release bounce and unnecessary momentum.
- [ ] A real touch-device check and the project's required tests passed, or the missing evidence is explicitly reported.

Adapted from Emil Kowalski's `gestures` skill. See [LICENSE](LICENSE) and the provenance reference. Do not describe compilation or documentation review as a completed device test.
