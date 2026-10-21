## Canvas and alignment

Viewtypes use a **1920 × 1080** canvas. Measurements use Kodi skin coordinates. Reuse the shared dimensions to maintain alignment when extending a viewtype.

## Poster-row composition

The poster row places information above the viewline and artwork, with the item count below. The information panel, viewline, first artwork item, and item count share an **80** left inset. Scrolling artwork can extend beyond that alignment.

| Role | Default | Defined by |
| --- | ---: | --- |
| Viewport padding | 80 | `view_pad` |
| Row-view information parent | x 80, y 80; 1120 × 420 | `Info_Panel_Dimensions` |
| Standard row container top | 510 | `view_row` |
| Listitem horizontal offset | x 80 | `view_offx` |
| Listitem vertical offset | y 80 relative to the row container | `List_Core` parameter `offset_y` |
| Row viewline text centre | x 80, y 520 | `View_Line` |
| Poster-row artwork top | y 590 | `view_row`, `List_Core` parameter `offset_y` |
| Poster-row artwork bottom | y 900 | `view_row`, `List_Core` parameter `offset_y`, `view_poster_item_h` |
| Item-count gutter text centre | x 80, y 960 | `Dimension_Bottombar`, `View_Line` |

![Row-view layout coordinates](https://raw.githubusercontent.com/wiki/jurialmunkey/skin.arctic.fuse.3/images/01-layout-coordinates.png)

## Poster-row spacing

Each poster occupies a **257.14**-wide item slot and uses **217.14 × 310** artwork. The difference between the slot width and artwork width leaves a **40** horizontal gap between adjacent artwork items.

| Measurement | Value | Defined by |
| --- | ---: | --- |
| Artwork width | 217.14 | `view_poster_item_w` |
| Artwork height | 310 | `view_poster_item_h` |
| Item slot width | 257.14 | `view_poster_itemlayout_w` |
| Horizontal artwork gap | 40 | Item slot width minus artwork width |
