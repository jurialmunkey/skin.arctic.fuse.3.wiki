# Wiki documentation rules

## Scope and conventions

- Document the real design and reusable patterns of Arctic Fuse 3. Describe the interface as it is implemented, rather than proposing a new design system.
- External design guides may inform documentation structure and visual presentation only. Never import their measurements, units, grids, margins, component specifications, terminology, or design recommendations as skin guidance. Do not name, cite, or link those references in the wiki.
- Keep each page focused on its stated subject. Viewtype layout guidance covers viewtypes and their information panels, artwork, viewlines, and item-count gutters; do not mix in dialogs, playback controls, keyboards, or unrelated skin components.
- Do not document skin version numbers or tie documentation to a specific skin release or source revision.
- Do not discuss aspect-ratio overrides or alternative aspect-ratio canvases.
- Always assume a 1920×1080 canvas when documenting layouts, dimensions, spacing, and alignment.
- State measurements in Kodi skin coordinates. Scaling an illustration for display must not change the measurements it reports.
- Never link to source code from wiki pages, including source files, code line references, commits, or source revisions.

## Establish the facts before writing

- Inspect the skin's local implementation and existing assets before writing guidance or making an illustration. A screenshot supports the explanation; it is not the authority for exact dimensions.
- Trace the actual viewtype from its window and view include through the shared includes, parameters, constants, and parent controls that determine its layout. Confirm which values the caller supplies rather than relying on an include's defaults alone.
- Check where a dimension is used, not just its name. Do not substitute a similarly named dialog or shared component for the viewtype being documented.
- Keep viewport padding (`view_pad`) and horizontal listitem offset (`view_offx`) distinct even when their numeric values match. Verify vertical offsets independently.
- Verify artwork dimensions separately from itemlayout dimensions. The visible item and the slot that advances the next item are different measurements; use the appropriate one for edges, gaps, and spacing.
- Resolve coordinates through their parents, including offsets and anchoring. Identify whether a reported position is an origin, an edge, a text centre, or a baseline; do not use these interchangeably.
- Check focused and unfocused layouts when their appearance affects the measurement. Distinguish artwork bounds from focus borders, shadows, and status indicators.
- Confirm a repeated pattern across the relevant viewtypes before describing it as shared. Label a value specific to a poster row or another viewtype accordingly; do not generalize from a single example.
- Do not invent a universal spacing scale, grid, ratio, or layout rule from a few matching values. If a value or behavior cannot be verified, investigate or omit it rather than guessing.

## Present the guidance

- Lead each page with a short explanation of its purpose and the design relationship it teaches. Move from the overall composition to the relevant measurements and then to specific viewtype examples.
- Use concise, descriptive headings and short sections that each explain one concept. Keep prose direct and practical; omit research narration, implementation history, and unrelated caveats.
- Pair a focused visual with the guidance it supports. Use separate figures for separate concepts instead of crowding one screenshot with every measurement.
- Use compact tables for comparable dimensions. Name the role, value, and coordinate meaning consistently; include a shared constant or include name only when it helps the reader apply the guidance.
- Explain relationships that help someone extend the skin consistently, such as alignment, item spacing, and information hierarchy. Avoid exhaustive inventories of internal controls.
- Show comparable viewtypes at the same scale and in the same order. Use matched examples or comparisons only when the distinction is verified in the skin; do not invent incorrect layouts to fill a presentation pattern.

## Develop the imagery

- Use real skin screenshots or existing skin assets for interface examples. Never generate, redraw, retouch, or replace interface content, artwork, labels, or controls to make an example fit the guidance.
- For abstract measurement diagrams, construct shapes from verified skin coordinates. Keep them visibly schematic rather than presenting them as captures of the interface.
- Keep screenshot content separate from the annotation layer. Prefer editable, reproducible compositions so labels can be corrected without repeatedly regenerating or degrading the screenshot.
- Give each figure one clear teaching purpose. Use consistent typography, annotation colours, label placement, scale, and surrounding space across the guide.
- Place measurement labels, dimension marks, and short leaders outside the screenshot. Do not draw lines, grids, bounding boxes, or other annotation overlays across or over the image. Leaders must stop at the screenshot edge.
- Keep callouts brief: the element name and necessary coordinate or size. Avoid formulas, explanatory footers, and implementation commentary inside the image; use the nearby table or guidance for essential detail.
- Do not add image descriptions, explanatory captions, or commentary about an image's contents, annotations, provenance, or preservation. Keep image alt text brief and functional.
- Preserve the full layout context when explaining screen positions. Use a clearly scoped detail figure only when the topic needs a closer view, and never stretch the screenshot to fit the composition.
- Store final imagery in the wiki's `images/` directory and keep the page reference aligned with the saved asset.

## Review before delivery

- Cross-check every number and label in the prose, tables, and imagery against the same verified viewtype and coordinate system.
- Inspect the final image at its intended reading size. Confirm that text is legible, labels do not collide, screenshot content is intact, and no annotation crosses the screenshot.
- Check the page for unrelated component details, unsupported generalizations, source-code links, release identifiers, and explanatory image captions before finishing.
