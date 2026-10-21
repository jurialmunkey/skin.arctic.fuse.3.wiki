# Foundations

A viewtype in MyVideoNav brings together the items being browsed, information about the current item, and the context of the current collection. These foundations explain the dimensions, elements, and design patterns that make those parts feel like one interface.

![Viewtype relationships](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-overview.png)

## Screen composition

Treat the screen as a composition with a clear hierarchy. The browsing area establishes what can be selected; the information area describes the current item; the viewline identifies the collection. Background artwork supports these elements without competing with text or the focus treatment.

![Viewtype composition](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-composition.png)

| Element | Design role |
| --- | --- |
| Browsing area | Presents the collection as repeated artwork or text items, with a clear current selection. |
| Information area | Gives the current item an identity through its title or logo, supporting details, plot, and metadata where shown. |
| Viewline | Identifies the current section and, where applicable, its sort context. |
| Item-count gutter | Gives collection context in a separate supporting area where shown. |
| Background | Provides atmosphere and artwork behind the foreground content. |

The position and amount of space given to each element depend on the layout. Carry the hierarchy and alignment relationships into an extension rather than assuming every viewtype uses the same arrangement or shows every element.

## Canvas and dimensions

Use a **1920 × 1080** canvas and state measurements in **Kodi skin coordinates**. The origin is the top-left corner; horizontal coordinates increase to the right and vertical coordinates increase downward.

![Canvas coordinates](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-canvas.png)

Shared dimensions give related elements a common reference:

| Dimension | Value | Purpose |
| --- | ---: | --- |
| Canvas width | 1920 | Full horizontal layout space. |
| Canvas height | 1080 | Full vertical layout space. |
| Viewport padding, `view_pad` | 80 | Shared inset used to align view elements such as the information area and viewline. |
| Horizontal listitem offset, `view_offx` | 80 | Shared offset used to place item content inside its layout slot. |

Viewport padding and the listitem offset serve different purposes even though their values match. Neither defines a universal margin around every control. Vertical positions, container bounds, and individual element sizes belong to the layout being extended.

## Alignment and spacing

Align related elements to shared edges. A section label, information block, and browsing content should read as parts of the same composition wherever their layout brings them onto a common edge. Preserve those relationships when changing the size or position of an element.

![Shared alignment](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-alignment.png)

Distinguish three kinds of space:

- **Outer space** separates the composition from the screen edges and neighbouring areas.
- **Internal padding** separates content from the bounds of its parent or item slot.
- **Item spacing** separates repeated visible items.

Resolve positions through their parent groups and internal offsets. A container's origin is not necessarily the visible edge of its first artwork item. Likewise, a text centre and the top of a text control are different alignment references.

Reuse dimensions for their established purpose. Matching numbers alone do not establish a spacing scale or make two offsets interchangeable.

## Items and artwork

Repeated items establish the browsing rhythm. Keep their artwork, labels, and status indicators consistent in size and placement so the collection remains easy to scan.

An **item slot** is the space allocated to one repeated item. **Artwork bounds** describe the visible image inside it. The slot determines how far the layout advances to the next item; the artwork dimensions determine the image's visible edges. Measure the gap between those visible edges, accounting for internal offsets, rather than treating the slot size as the image size.

![Item geometry](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-items.png)

Treat focus borders, shadows, and status indicators separately from artwork bounds. Allow room for these treatments when checking neighbouring items and the edges of the browsing area.

## Information hierarchy

Give the current item's title or logo a clear identity, then use supporting details, plot, and metadata to add context. Reuse the skin's existing typography, colours, artwork treatments, and information components to preserve that hierarchy.

![Information hierarchy](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-hierarchy.png)

Keep collection information distinct from item information. The viewline describes where the user is browsing; the information area describes the current item. Supporting elements such as item counts should remain visually secondary to the selection and its identity.

## Focus and movement

Focus is part of the layout. The current selection must remain recognisable as the user moves through the collection, and its appearance should fit within the space allowed by the surrounding composition.

![Item focus](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-focus.png)

Check both focused and unfocused item treatments. Review their labels, artwork, indicators, and effects together, including at the first and last visible positions. Preserve the established movement between browsing content and its scrollbar or navigation controls so visual placement and navigation remain consistent.

## Reusing the skin's patterns

Start with the shared elements and layout patterns already used by the skin. Reuse their dimensions and treatments, and extend a related component with a small set of parameters when necessary.

![Shared visual patterns](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/foundations-patterns.png)

Judge an extension by how its parts work together: clear hierarchy, deliberate alignment, consistent item spacing, readable information, and room for focus. Detailed layout guidance should give the measurements for that particular arrangement while retaining these shared principles.
