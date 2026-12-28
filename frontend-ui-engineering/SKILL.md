---
name: frontend-ui-engineering
description: Build and refine frontend interfaces through composition, clear state ownership, accessibility, and consistent visual behavior. Use the current project's framework, design system, and interaction contracts.
metadata:
  version: "1.0.0"
---

# Frontend UI engineering

Use this skill when creating or changing UI components, forms, page layouts, styles, interaction states or motion. Pure backend, tooling and test-only work without a UI change follows its own workflow.

Read the current repository's UI instructions and applicable design contracts first. Inspect the actual framework versions, components, tokens, state patterns and production consumers. Project rules determine navigation, form composition, catalog requirements, reversibility and acceptance checks; this skill supplies reusable implementation guidance.

## Reuse the design system

- Find a compatible existing component or recipe before adding another. Trace its behavior as well as its appearance; similar styling alone does not make two contracts interchangeable.
- Use the project's color, spacing, typography and radius tokens. Keep light/dark states and neighboring elements consistent.
- Prefer flat surfaces or restrained gradients when they fit the product. Give hierarchy, alignment and density a clear purpose; avoid decorative effects that obscure the task.
- Use realistic content from the product's domain, including long and empty values. Placeholder copy should expose the layout's actual constraints.
- Inspect the project's component catalog when its workflow requires it. Update affected examples and verify real consumers under that workflow.

## Prefer composition over configuration

Use composable regions instead of a component with many unrelated layout switches:

```tsx
<Card>
  <CardHeader>
    <CardTitle>Recent activity</CardTitle>
  </CardHeader>
  <CardBody>
    <ActivityList items={items} />
  </CardBody>
</Card>
```

A `headerSize`, `bodyPadding`, `bodyContent` and similar prop for every arrangement can make a simple layout harder to change. Use explicit composition when those regions vary independently; retain configuration that represents a real shared behavior.

## Separate data and presentation

Keep loading, mutation and shared-state logic understandable apart from layout. In React, a container can select data and render the relevant state while a presentation component receives a small, explicit contract:

```tsx
export function ActivityPanel() {
  const { items, isLoading } = useActivity();

  if (isLoading) return <ActivitySkeleton />;
  if (items.length === 0) return <EmptyState message="No activity yet" />;

  return <ActivityList items={items} />;
}
```

Use the framework's existing patterns. Extract a boundary when it clarifies a consumer or isolates meaningful behavior; do not add container layers mechanically.

## Choose the simplest suitable state owner

1. Local state holds transient state owned by one component, such as focus, an input draft or a disclosure.
2. URL state holds shareable filters, pagination and searches when the navigation contract calls for them.
3. Shared application state holds data or interactions that span consumers, using the project's existing store and update conventions.

Keep derived values derived. Preserve existing immutability, cancellation, error and concurrency contracts. Follow the project's mutation and recovery behavior before considering a different history or state engine.

## Make states usable

- Use semantic controls and accessible names. Preserve keyboard access, visible focus and meaningful status/error feedback.
- Design loading, empty, error, disabled and success states alongside the ordinary flow. Keep actions and their consequences clear.
- Check text wrapping, overflow, scrolling and action reachability at supported viewport sizes with representative content.
- Keep animation purposeful and interruptible, and respect reduced-motion preferences. Prefer inexpensive transform/opacity changes when they express the intended effect.
- Verify interaction and presentation in the actual browser using the project's required evidence. Compare an approved reference at matching conditions when the workflow requires fidelity; a clean console alone does not establish visual correspondence.
