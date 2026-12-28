# Implementing and Reviewing Gestures

## Choose the Existing Boundary

Inspect the project before choosing a component or adding a dependency. Reuse its established drawer, sheet, sortable system, or pointer controller when that already owns focus, scroll locking, cancellation, and hit testing. Vaul is one possible sheet implementation, not a mandatory default. A low-level custom drag is appropriate only when the approved interaction is not already covered.

Keep decorative animation decisions separate from the product action. Dismissing a notification and deleting stored data are different outcomes; the example below only notifies its parent of a dismissal.

## Tracking and Release

- Tracking reads the current pointer and writes one position value, with no easing between the two. Boundary rubber-banding is an intentional exception to exact 1:1 movement.
- Release chooses a destination from current position and signed velocity. Use the element's current position, not only the latest gesture's relative offset: the user may have caught it halfway through an earlier animation.
- A physics-based Motion spring can carry release velocity. A `duration`/`bounce` spring starts from rest and does not honor `velocity`; merely adding that option does not fix it.
- `visualDuration` is another velocity-aware option in Motion versions that document it. Verify the installed version rather than assuming support. The example deliberately uses physics parameters.
- Reduced motion uses a short non-bouncy settle. A button can perform the action immediately using the project's existing feedback behavior.

## Self-Contained Motion/React Example

This vertical swipe card is an integration reference, not a complete modal or sheet. It has not been TypeScript-compiled or runtime-tested as part of this import; verify it with the consuming project's installed dependencies before reuse. The parent owns visibility and the product action. `travel` is the measured positive distance needed to move the card fully out of view; validate it for the actual layout. Thresholds and spring constants below are starting points, not design-system requirements.

Use the project's existing import source. This example uses `motion/react`; projects already using the equivalent `framer-motion` API should keep that dependency instead of installing a duplicate.

```tsx
import { useCallback, useEffect, useRef } from "react";
import type { ReactNode } from "react";
import {
  animate,
  motion,
  useDragControls,
  useMotionValue,
  useReducedMotion,
} from "motion/react";

export function shouldDismiss(
  position: number,
  velocity: number,
  travel: number,
): boolean {
  // A strong opening flick cancels even after crossing the distance threshold.
  return velocity >= 500 || (velocity > -500 && position >= travel * 0.45);
}

export const releaseSpring = {
  type: "spring" as const,
  stiffness: 420,
  damping: 38,
  mass: 1,
};

export function SwipeCard({
  travel,
  onDismiss,
  children,
}: {
  travel: number;
  onDismiss: () => void;
  children: ReactNode;
}) {
  const y = useMotionValue(0);
  const dragControls = useDragControls();
  const reduceMotion = useReducedMotion();
  const playback = useRef<ReturnType<typeof animate> | null>(null);
  const cancelled = useRef(false);

  const stopRelease = useCallback(() => {
    playback.current?.stop();
    playback.current = null;
  }, []);

  useEffect(() => () => stopRelease(), [stopRelease]);

  function release(velocity: number) {
    stopRelease();
    const dismiss = shouldDismiss(y.get(), velocity, travel);
    const next = animate(y, dismiss ? travel : 0, reduceMotion
      ? { type: "tween", duration: 0.1, ease: "linear" }
      : { ...releaseSpring, velocity });

    playback.current = next;
    void next.then(() => {
      // A stopped release must not dismiss a card grabbed or reopened later.
      if (playback.current !== next) return;
      playback.current = null;
      if (dismiss) onDismiss();
    });
  }

  return (
    <motion.div
      drag="y"
      dragControls={dragControls}
      dragListener={false}
      dragConstraints={{ top: 0 }}
      dragElastic={0.2}
      dragMomentum={false}
      onPointerCancelCapture={() => {
        cancelled.current = true;
        stopRelease();
        y.set(0);
      }}
      onDragEnd={(_, info) => {
        if (cancelled.current) return;
        release(info.velocity.y);
      }}
      style={{ y }}
    >
      <div
        aria-hidden="true"
        style={{ touchAction: "pan-x pinch-zoom", minHeight: 44 }}
        onPointerDown={(event) => {
          if (!event.isPrimary || event.button !== 0) return;
          cancelled.current = false;
          stopRelease();
          dragControls.start(event);
        }}
      >
        Drag down
      </div>
      {children}
      <button
        type="button"
        onClick={() => {
          stopRelease();
          onDismiss();
        }}
      >
        Dismiss
      </button>
    </motion.div>
  );
}
```

The handle alone starts the drag, so pressing a nested button does not implicitly start dragging. The native button supplies the equivalent click, tap, and keyboard action; it does not perform an animation with drag-release bounce. Scope the `touch-action` policy to the actual handle and verify surrounding scroll containers on the target browser.

The capture-phase cancellation handler invalidates any release and resets the position without committing dismissal. Confirm the target browser and component library deliver that signal in the expected order; test OS/browser cancellation, multiple pointers, and lost capture before shipping. Unmount also invalidates an unfinished release through the effect cleanup.

## Linked Values

When a component has an overlay or another coupled surface, derive it from the same position rather than starting a separate animation:

```tsx
const overlayOpacity = useTransform(y, [0, travel], [1, 0]);
```

Import `useTransform` from the project's motion library. This is an optional fragment; the card above does not need an overlay.

## CSS-Only Components and Interruption

A library with CSS transitions can still be a good solution if it preserves the current computed position when interrupted. A keyframe sequence that restarts at a fixed endpoint is a poor fit for direct manipulation, but that is not a universal inability of CSS animations: the Web Animations API exposes animation objects and their playback state. Prefer the component library's tested mechanism over building a second state machine around it.

## Accessible Actions and Hold Gestures

- Expose the same necessary outcome through a visible button or appropriate existing control, operable by click/tap and keyboard. Keyboard support alone does not provide the single-pointer alternative to dragging.
- For reordering, provide an accessible non-drag path consistent with the product, such as move-up/move-down controls. Do not implement a second reorder model outside the existing library.
- Keep the product's focus handling, Escape behavior, labels, and announcements. A gesture implementation does not replace modal accessibility requirements where a modal is actually approved.
- For hold-to-confirm, show linear elapsed-time progress. Releasing early cancels without performing the action; provide an equivalent non-hold confirmation route.
- Keep destructive actions behind the existing confirmation or undo contract. A visually pleasing swipe is not authorization to delete data.

## Device Verification

Test a short slow drag, a long slow drag, a short fast closing flick, a fast opening flick, catch-and-reverse during closing, repeated rapid input, pointer cancellation, nested interactive controls, scroll handoff, keyboard-only operation, and reduced motion. Inspect the project's required browsers and an actual phone; report desktop-only evidence as desktop-only. Check for dropped frames without relying on render timing alone.

## Primary References

- [Motion transitions and spring options](https://motion.dev/docs/react-transitions)
- [Motion spring generator](https://motion.dev/docs/spring)
- [Motion drag controls](https://motion.dev/docs/react-use-drag-controls)
- [WCAG 2.2: Understanding Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
- [MDN: Element.getAnimations](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAnimations)
