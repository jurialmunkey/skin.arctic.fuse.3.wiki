# Viewtype positioning

## Positioning and sizing at a glance

| Element | Position and size |
|---|---|
| Outer alignment | Left inset **80 px**; right inset **80 px** |
| Spacing | Outer margins **80 px**; poster gaps **40 px** |
| Title | **80 px** from the left and top edges; **640 × 140 px** |
| Information bands | Information line **80 px** high; tagline and plot **120 px** high |
| Plot | **80 px** from the left edge; **800 px** wide |
| Status indicator | **64 × 64 px**; right edge **25 px** inside poster right edge; centre aligned with poster bottom |
| Row poster bottom | **180 px above screen bottom** |
| Footer area | Bottom edge **80 px above screen bottom**; height **40 px**; side insets **80 px** |

## 1. Alignment and title

The title, section heading and first poster are aligned **80 px from the screen's left edge** in both views. In Poster Row, the information line, plot and ratings share this alignment.

The right alignment guide is **80 px from the screen's right edge**. The span between the left and right guides is **1760 px**.

![Poster Row wireframe: left-side elements align 80 pixels from the left edge and the right guide sits 80 pixels from the right edge; heading centre is 520 pixels from the top, poster top is 590 pixels from the top, and poster bottom is 180 pixels above the screen bottom.](images/viewtype-positioning/01-poster-row.png)

*Figure 1. Poster Row: 80 px side insets and a poster bottom 180 px above the screen bottom.*

The title occupies a **640 × 140 px** area, **80 px from the left and top edges**. Logos are left-aligned and retain their proportions within this area.

## 2. Heading and poster spacing

The heading and first poster are **260 px higher** in Poster Wall than in Poster Row. The title remains **80 px from the left and top edges**.

![Poster Wall wireframe: title remains 80 pixels from the left and top edges, the right guide is 80 pixels from the right edge, heading centre is 260 pixels from the top, and first poster top is 330 pixels from the top; the second row's poster bottom is 90 pixels above the screen bottom.](images/viewtype-positioning/02-poster-wall.png)

*Figure 2. Poster Wall: the second row's poster bottom is 90 px above the screen bottom.*

| Anchor or interval | Poster Row | Poster Wall |
|---|---:|---:|
| Heading label box top — from screen top | 480 | 220 |
| Heading vertical centre — from screen top | 520 | 260 |
| Heading label box bottom — from screen top | 560 | 300 |
| First poster top — from screen top | 590 | 330 |
| Heading centre → poster top | **70** | **70** |
| Heading box bottom → poster top | **30** | **30** |

![Enlarged heading detail showing an 80-pixel label box, 70 pixels from its centre to the artwork top, and 30 pixels from its bottom boundary to the artwork.](images/viewtype-positioning/03-heading-spacing.png)

*Figure 3. The 70 px interval includes the lower half of the 80 px heading box. It leaves 30 px of clear space below that box.*

## 3. Poster grid

Poster dimensions and cell dimensions are the same in both views:

| Measurement | Width | Height |
|---|---:|---:|
| Poster artwork | 217.14 | 310 |
| Repeating cell | 257.14 | 350 |
| Difference / clear gap | **40** | **40** |

![Two columns and two rows of neutral posters with cell boundaries, showing artwork 217.14 by 310, cells 257.14 by 350, and 40-pixel horizontal and vertical gaps.](images/viewtype-positioning/04-poster-spacing.png)

*Figure 4. Posters are 217.14 × 310 px, with 40 px horizontal and vertical gaps.*

Columns repeat every **257.14 px**. Seven posters fit between the **80 px left and right margins**, allowing for rounding.

Wall rows repeat every **350 px**, with the first two rows starting **330 px** and **680 px** below the screen top. The next row begins **50 px above the screen bottom**, leaving a partial row visible.

Poster bottom positions in the illustrated views:

| Poster bottom | Distance above screen bottom |
|---|---:|
| Poster Row | **180 px** |
| Wall, first row | 440 px |
| Wall, second row | **90 px** |

Wall row positions are shown at the illustrated scroll position.

The cell dimensions describe the **repeat interval**: the distance from one poster's left or top edge to the same edge of its neighbour. The gap between the artwork itself is **40 px** in both directions. Poster proportions in these examples are approximately **0.700:1**.

## 4. Information bands

Information bands in the illustrated Poster Row movie layout:

| Element | Vertical allocation | Positioning detail |
|---|---|---|
| Title / logo | y=80–220 | 140 px title area; logo preserves its proportions |
| Information line | y=220–300 | 80 px band; content centred vertically |
| Tagline and plot | y=300–420 | 40 px tagline, followed by an 80 px plot box |
| Ratings / end time | y=440–480 | 40 px line, separated from the plot by 20 px |

The plot starts **80 px from the screen's left edge** and is **800 px wide**.

## 5. Focus frame and status indicator

The focus frame extends **3 px outside every artwork edge**. For a **217.14 × 310 px** poster, its outer bounds are **223.14 × 316 px**.

![Poster focus and indicator detail: the focus frame extends 3 pixels below the poster bottom; the 64 by 64 indicator area is centred on the poster bottom, with its lower edge 32 pixels below it, and inset 25 pixels from the right edge.](images/viewtype-positioning/05-focus-indicator.png)

*Figure 5. The indicator centre aligns with the poster bottom. Its right edge is 25 px inside the poster right edge.*

The status indicator occupies a **64 × 64 px area**. Its right edge is **25 px inside the artwork's right edge**, and its vertical centre lies on the artwork's bottom edge. Its area therefore extends **32 px above and below** that edge. The visible symbol is smaller than the surrounding area.

In Poster Row, the indicator centre is therefore **180 px above the screen bottom**, and the lower edge of its area is **148 px above the screen bottom**. The focus frame's lower edge is **177 px above the screen bottom**, or **3 px below the poster bottom**.

The **3 px** measurement describes how far the focus frame extends beyond the artwork. It does not specify the frame's stroke thickness.

## 6. Footer positions

![Lower-screen Row detail: poster bottom is 180 pixels above the screen bottom, item-count centre is 120 pixels above it, and footer bottom edge is 80 pixels above it. The item-count centre is 60 pixels below the poster bottom; the footer bottom edge is 100 pixels below it.](images/viewtype-positioning/06-bottom-anchors.png)

*Figure 6. The item-count centre is 60 px below the poster bottom. The footer bottom edge is 100 px below it.*

| Row element's anchor | Above screen bottom | Relative to poster bottom |
|---|---:|---|
| Poster bottom | **180 px** | Shared reference |
| Indicator centre | 180 px | Aligned: **0 px** |
| Focus frame lower edge | 177 px | **3 px below** |
| Indicator area lower edge | 148 px | **32 px below** |
| Item-count centre | **120 px** | **60 px below** |
| Footer area top edge | 120 px | 60 px below |
| Footer area bottom edge | **80 px** | **100 px below** |

The footer reference area is **40 px high**, with its bottom edge **80 px above the screen bottom** and **80 px side margins**. The item count is centred **120 px above the screen bottom**, within an **80 px** text area. The right edge of the studio-logo and playback-information area is **80 px from the screen's right edge**.

