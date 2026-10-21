## Canvas and alignment

The canvas is **1920 × 1080**. Measurements use Kodi skin coordinates; reuse named dimensions rather than scaling individual values by guesswork.

The recurring composition places information above a horizontal artwork row. Shared furniture and content align to an **80** inset. Backgrounds and scrolling items can extend beyond that alignment.

| Role | Default | Defined by |
| --- | ---: | --- |
| Viewtype outer alignment | 80 | `view_pad`, `view_offx` |
| Row information parent | x 80, y 80; 1120 × 420 | `Info_Panel_Dimensions` |
| Standard row container top | 510 | `view_row` |
| List item group offset | x 80, y 80 | `List_Core` defaults |

![Annotated bundled row-poster screenshot showing the row information parent at x 80 y 80, list container origin at y 510 and artwork top at y 590](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/01-layout-coordinates.png)

## Spacing hierarchy

Use **20 / 40 / 80** as the recurring spacing vocabulary: small internal separation, container inset, and major alignment. This is an observed pattern, not a universal snapping grid.
