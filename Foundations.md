## Canvas and alignment

The canvas is **1920 × 1080**. Measurements use Kodi skin coordinates; reuse named dimensions rather than scaling individual values by guesswork.

The recurring composition places information above a horizontal artwork row. Shared furniture and content align to an **80** inset. Backgrounds and scrolling items can extend beyond that alignment.

| Role | Default | Defined by |
| --- | ---: | --- |
| Viewport padding | 80 | `view_pad` |
| Row-view information parent | x 80, y 80; 1120 × 420 | `Info_Panel_Dimensions` |
| Standard row container top | 510 | `view_row` |
| Listitem offset | x 80, y 80 | `view_offx` |
| Row viewline text centre | x 80, y 520 | `View_Line` |
| Poster-row item bottom | 900 | `view_row` + item offset y + `view_poster_item_h` |
| Item-count gutter text centre | x 80, y 960 | `Dimension_Bottombar`, `View_Line` |

![Row-view layout coordinates](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/01-layout-coordinates.png)

## Spacing hierarchy

Use **20 / 40 / 80** as the recurring spacing vocabulary: small internal separation, container inset, and major alignment. This is an observed pattern, not a universal snapping grid.
