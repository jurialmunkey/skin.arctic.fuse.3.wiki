## Canvas and alignment

The canvas is **1920 × 1080**. Measurements use Kodi skin coordinates; reuse named dimensions rather than scaling individual values by guesswork.

The recurring composition places information above a horizontal artwork row. Shared furniture and content align to an **80** inset. Backgrounds and scrolling items can extend beyond that alignment.

| Role | Default | Defined by |
| --- | ---: | --- |
| Main outer alignment | 80 | `view_pad`, `view_offx` |
| Row information parent | x 80, y 80; 1120 × 420 | `Info_Panel_Dimensions` |
| Information-dialog content inset | 80 sides, 180 top/bottom | `Dimension_Info`; separate from the row information panel |
| Standard row container top | 510 | `view_row` |
| List item group offset | x 80, y 80 | `List_Core` defaults |
| Dialog content padding | 40 each side | `Size_Dialog_Pad` |
| Nested button group padding and gap | 20 each | `Size_Grouplist_Pad`, `Part_Button_Grouplist` |

![Annotated bundled row-poster screenshot showing the row information parent at x 80 y 80, list container origin at y 510 and artwork top at y 590](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/01-layout-coordinates.png)

## Spacing hierarchy

Use **20 / 40 / 80** as the recurring spacing vocabulary: small internal separation, container inset, and major alignment. This is an observed pattern, not a universal snapping grid. Playback spacing uses **37**, keyboard padding uses **10**, and individual text regions have optical adjustments.

Distinguish four measurements when composing a screen: the outer allocation, padding inside its containers, the list slot that advances each item, and the artwork or control inside that slot. Nested padding adds up; a texture's `border` specifies how it is sliced when resized, not a general corner-radius token.

**Spacing code:** [Size_Dialog_Pad](https://github.com/jurialmunkey/skin.arctic.fuse.3/blob/926eb1de9ea8899471c31b518ecd528272cb4503/1080i/Dialog_Sizes.xml#L25); [Size_Grouplist_Pad](https://github.com/jurialmunkey/skin.arctic.fuse.3/blob/926eb1de9ea8899471c31b518ecd528272cb4503/1080i/Dialog_Sizes.xml#L18); [Part_Button_Grouplist](https://github.com/jurialmunkey/skin.arctic.fuse.3/blob/926eb1de9ea8899471c31b518ecd528272cb4503/1080i/Dialog_Parts.xml#L151).
