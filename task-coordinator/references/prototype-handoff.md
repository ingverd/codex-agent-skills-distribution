# Transfer an approved prototype

Use this reference when a parent has already produced a prototype for a child to integrate. Apply the project's UI/prototype protocol and required UI skills. A prototype without an explicit user selection is still exploration.

## Parent supplies an inspectable reference

Pass all three complementary forms:

- **Selected source and assets:** an unchanged, accessible version of the chosen variant, including styles, fonts/assets it depends on and the command or route to open it. A running localhost URL alone is insufficient. On another host, provide the same version through an authorized accessible location. Keep disposable prototype code isolated from production imports and planning PR code.
- **Reference screenshots:** the selected variant in its real page surroundings at the agreed viewport, theme and significant interaction states. Record viewport, browser zoom and representative content/state. Use fixtures or synthetic data, not production personal content. Screenshots supplement source and working interactions.
- **Visual acceptance in the existing Issue:** selected direction and only the essential dimensions/proportions, content width, spacing/alignment, typography, density, placement, responsive rules and interaction behavior. Distinguish fixed sizes from flexible ones. Reuse existing requirements rather than writing a second specification. A local path or chat memory alone is not a durable design decision.

Identify the selected version and the user's recorded choice in the dispatch. Preserve the reference unchanged until integration has been compared and accepted. Follow project rules for a selection that changes the governing contract; a coordination message cannot silently amend it.

## Child integrates with visual fidelity

Open the selected prototype in a real browser and inspect its source before implementing. Verify that the files and rendered state correspond to the selected version. If evidence is inaccessible or contradicts the contract, ask the user directly about the concrete missing decision; do not recreate the design from a vague description.

Adapt internal code structure to the existing application while preserving approved geometry, composition and behavior. A standard component with a different height, convenient replacement spacing tokens or simplified responsive layout is not equivalent merely because it functions. Material design changes require explicit selection and the project's normal persistence before proceeding.

Compare the implementation and reference in the browser with matching viewport, theme, zoom, fonts and representative content. Inspect neighboring elements, text wrapping, overflow, focus and relevant states. Measure elements when geometry is in question. Ordinary rendering differences do not justify changed proportions. A clean console and passing interaction tests do not prove visual correspondence.

Use direct comparison and necessary browser measurements. Do not introduce screenshot-test infrastructure solely for this handoff.

## Return comparison before removing the reference

The child sends comparable reference/implementation screenshots and a short comparison result to the parent. The parent checks them when that message arrives; it does not monitor the work in progress. No new user design approval is needed when the result matches the existing choice.

Apply the repository's required comparison, readiness and cleanup timing. Retain the reference until the parent's correspondence check is complete, then follow the approved prototype-cleanup procedure. Keep essential accepted visual requirements in the existing task contract. Do not delete the reference immediately after sending its location or declare visual completion when comparison has not been possible.
