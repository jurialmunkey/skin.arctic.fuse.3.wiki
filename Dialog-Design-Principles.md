# Dialog design principles

Reference canvas: **1920 × 1080, 16:9**. Measurements are in pixels, at settled dialog positions.

## Dialog composition

![A main column containing a heading, body and optional help band, beside a right-side action stack that starts at the panel top.](images/dialog-design/composition.png)

A dialog combines a panel, content columns and optional companion columns.

| Part | Arrangement | Used in |
|---|---|---|
| Content column | Heading above a list, text or preview body | All basic dialog types |
| Action panel | Full-height column on the right | Selection, settings, add-on information |
| Artwork column | Full-height column on the left | Plot, versions, expanded context menu |
| Category column | Heading and list before the main content | Add-on settings |
| Lower band | Help or navigation within the body | Settings, view chooser, options |
| Icon tray | Narrow strip inside the menu body | Context menu |

## Typography

![Dialog typography samples rendered with the skin's Inter fonts, showing headings, body text, list labels, action labels and secondary text at twice their defined size.](images/dialog-design/typography.png)

Default font set: **Inter**. Font sizes are separate from the surrounding label-box heights. Enlarged illustrations scale both together.

| Element | Font definition | Font | Defined size |
|---|---|---|---:|
| Dialog heading / body subheading | `font_midi_bold` | Inter Bold | 32 px |
| Plot / information body | `font_midi_plot` | Inter Regular; line-spacing multiplier **1.455** | 32 px |
| Simple list / settings label | `font_main` | Inter Regular | 28 px |
| Detailed primary label | `font_main_bold` | Inter Bold | 28 px |
| Detailed secondary label / help text | `font_tiny` | Inter Regular | 21 px |
| Action button label | `font_mini_bold` | Inter Bold | 24 px |
| Item count / page summary | `font_hint_bold` | Inter Bold, uppercase | 15 px |
| Context-menu tray focus label | `font_hint` | Inter Regular | 15 px |
| View chooser: previous / next | `font_mini` | Inter Regular | 24 px |
| View chooser: current label | `font_main_bold` | Inter Bold | 28 px |
| Keyboard entry / character keys | `font_midi` | Inter Regular | 32 px |
| Keyboard symbols | `font_midi_iconic` / `font_main_iconic` | Font Awesome Solid | 34 / 30 px |
| Widget info switcher | `font_main_bold` | Inter Bold | 28 px |

## Heading and close control

![Enlarged header detail with a 120-pixel header, a 40-pixel-high heading box inset 40 pixels from the left and top, an 80-pixel close-control area, and a list inset 20 pixels below the body top.](images/dialog-design/header-spacing.png)

The heading belongs to its **content column**. Artwork and action columns have their own layout.

| Part | Layout relative to the column |
|---|---|
| Heading band | **120 px high**; body begins below it |
| Title | **Inter Bold 32 px**, left-aligned; **40 px** left and top insets; **40 px-high** label box |
| Title right limit | **120 px** inside column right edge |
| Close control | **80 × 80 px** area; circular focus shape |
| Title and close centre | **60 px below panel top**; close centre **60 px inside column right edge** |
| Category variation | **40 px** title right inset; no separate close control |

Repeated in selection, information, plot and options; settings has headings above categories and settings.

### Heading divider and details

![Two heading separators: a plain line inset 40 px from the column sides, and a line containing an item/page summary with a rule continuing to its right. Both sit 120 px below panel top.](images/dialog-design/header-divider.png)

The line separates the heading from the body. It can be plain or share its row with item counts, page counts or other relevant details.

| Part or variation | Layout |
|---|---|
| Divider position | **120 px below panel top**, at the heading/body boundary |
| Plain line | **1 px** thick; **40 px** inside column sides |
| With details | Left-aligned details, then a **20 px gap** and a line continuing right |
| Details area | **20 px high**, centred on the divider; **40 px** column side insets |
| Details font | `font_hint_bold`, **Inter Bold 15 px**, uppercase |
| Typical details | Item count, current/total pages, or contextual information |
| List below | Starts **20 px below** the heading/body boundary |

## Content body and scrolling

![List and text bodies below a shared header boundary: list insets are 20 px and text alignment guides are 40 px on all sides.](images/dialog-design/body-patterns.png)

The body extends from the heading bottom to the column bottom. Lower bands reduce its scrolling area.

| Content | Inner spacing |
|---|---|
| List | **20 px** on all sides |
| Text alignment guide | **40 px** on all sides; illustrated bounds follow this guide |
| Actual text box | **40 px** sides; **32 px** top; **30 px** bottom. Extends **8 px above** and **10 px below** the guide to allow room for tall ascenders and long descenders. |
| Scrollbar | Centre on column right edge; **20 px** top and bottom insets within the scrolling body |
| Settings help | Reserve **80 px** below the list |
| Navigation or tray | Reserve a lower region within the body |

## List rows

![A simple row with a centred selection mark and one label, followed by a detailed row with an image area and two vertically centred text lines.](images/dialog-design/list-patterns.png)

Repeat rows across the body's inset width. Focus changes emphasis; selection marks the chosen item without moving its contents.

| Row part or variation | Layout |
|---|---|
| Simple selection | **80 px** row height |
| Detailed selection | **128 px** row height |
| Video version | **160 px** row height |
| Simple selection mark | **28 × 28 px**; centre **40 px from row left edge**, vertically centred |
| Simple label | Starts **80 px from row left edge** |
| Detailed labels | Centred **60 px-high** group; two **30 px** lines, or one centred label |
| Focus | Rounded row highlight; text and symbol emphasis |
| Settings/category variation | Same inset list body; labels and value controls use their own row arrangement |

## Settings controls

![Unfocused settings controls with subtle row backgrounds: action, checked and unchecked radio controls, value selector, text entry, slider, colour swatch and section label.](images/dialog-design/settings-controls.png)

Settings rows use **80 px height**, a **40 px left label inset** and `font_main` (**Inter Regular 28 px**). The examples show **enabled, unfocused controls**, with the value or control on the right.

| Type | Appearance and use |
|---|---|
| Action button | Label, optionally with a right-aligned value; opens or performs an action |
| Radio button | Circular checked/unchecked indicator; **28 px** indicator height; records the setting independently of focus |
| Value selector | Current value with **30 × 30 px** step-arrow areas |
| Text entry | Editable value within the row; retains the common label alignment |
| Slider | Horizontal track and nib; extended settings variant has a **120 × 12 px** track and **560 px** text allocation |
| Colour picker | **84 × 24 px** mask area beside the label; its visible colour swatch is **24 × 24 px** |
| Section label | Non-interactive, subdued uppercase text; `font_hint_bold`, **Inter Bold 15 px**, in a **40 px-high** box after a **40 px top offset** |

Unfocused rows retain a subtle background and normal label/indicator emphasis. A checked radio or coloured swatch represents its value, independently of focus.

## Action panels

| Variation | Used in | Arrangement |
|---|---|---|
| Labelled button panel | Selection, settings, add-on information | Separate **320 px** column; buttons start near panel top |
| Context-menu icon tray | Context menu | **120 px** strip inside menu body, below heading; separated from the main list by a divider |

![A 320 px action column with 280 by 80 px buttons spaced 20 px apart, beside an enlarged button showing its icon and label areas.](images/dialog-design/action-panel.png)

The same action panel attaches to selection, settings and information columns.

| Part | Layout |
|---|---|
| Column | **320 px wide**, beside main content; subtle dividing edge |
| Stack | Starts **20 px below panel top**, independently of the content heading |
| Buttons | **280 × 80 px**; **20 px** side insets and vertical gaps |
| Button shape | Capsule with fully rounded **40 px-radius** ends at **80 px** height |
| Icon area | **40 × 40 px**; **20 px** from button left edge |
| Label area | Starts **80 px** from button left edge; ends **30 px** inside right edge; **170 px wide** |
| Label font | **Inter Bold 24 px** |
| Icon rendering | Skin icon artwork; **40 × 40 px** layout area, with the image extended **8 px** on each side before its transparent padding |
| Vertical alignment | Icon and label centred in button |
| Variations | Text-only keeps label alignment; secondary value aligns right |
| States | Focus changes highlight and emphasis; disabled text is subdued |

![Context-menu icon tray without focus and with Wiki focused. Each 80 px-square element sits within a dashed 100 px-square repeat cell, leaving 20 px padding on the right and below. Focus adds a circle within the 80 px element, raises the icon and shows a label.](images/dialog-design/action-trays.png)

The **context-menu icon tray** uses icon-only cells; a focused cell adds a circular highlight and a label.

| Tray part or state | Layout |
|---|---|
| Placement | Rightmost **120 px** of context-menu body; main buttons narrow beside it |
| Tray element | **80 × 80 px**; the focused circle fits this area |
| Repeat cell / padding | **100 × 100 px** for spacing only; **20 px** padding to the right and below the element |
| Icon area | **40 × 40 px**, with the same icon padding treatment as action buttons |
| Unfocused | Icon only; vertical centre **40 px below cell top** |
| Focused | **80 px-diameter** circular highlight, centred on the original icon position |
| Focused icon | Shifts **10 px up**; centre **30 px below cell top** |
| Focus label | Appears below icon; `font_hint`, **Inter Regular 15 px**; centred in a **56 px-wide** area |
| Focus colours | Highlight, icon and label use the theme's focus colours |

## Artwork beside content

![A shared artwork-and-content arrangement with a 560 px artwork column, 480 by 720 px poster and 960 px text column.](images/dialog-design/plot.png)

A shared artwork column precedes the heading-and-body column in plot, version and expanded context dialogs.

| Part | Layout |
|---|---|
| Artwork column | **560 px wide**; no heading band |
| Insets | **40 px** on every side |
| Poster | **480 × 720 px** |
| Square | **480 × 480 px** |
| Logo after square | **480 × 200 px** area; **40 px** gap |
| Adjacent content | Own **120 px heading**, then list or text body |
| Poster-to-text gap | **80 px**: artwork's **40 px** right inset + text's **40 px** left inset |
| Text-only variation | Omit artwork column; retain heading and body |

## Panel sizes and screen placement

![Centred panel with 200 px side margins, 140 px top and bottom margins, and a surrounding layout area extending 40 px beyond its edges.](images/dialog-design/panel-placement.png)

Dimensions describe the **visible panel boundary**, excluding shadow. Its surrounding layout area extends **40 px beyond each edge**.

| Panel | Width × height | Side edges inward from screen sides | Top below screen top / bottom above screen bottom |
|---|---:|---|---:|
| Selection | 880 × 800 | 520 px each | 140 px each |
| Selection with actions | 1200 × 800 | 360 px each | 140 px each |
| Compact context, full height | 560 × 800 | 680 px each | 140 px each |
| Expanded context | 1120 × 800 | 400 px each | 140 px each |
| Settings, information, plot with artwork | 1520 × 800 | 200 px each | 140 px each |
| Text-only plot | 1200 × 800 | 360 px each | 140 px each |
| Settings | 1200 × 800 | 360 px each | 140 px each |
| Keyboard | 1430 × 800 | 245 px each | 140 px each |
| Options | 560 × 1000 | Right edge: 40 px | 40 px each |

Centred panels share a centre **960 px from screen left** and **540 px below screen top**.

## Dialog combinations

![Six neutral dialog wireframes on 1920 by 1080 canvases: centred selection, compact context menu, right-side options, three-column settings, information with actions, and artwork with plot text.](images/dialog-design/dialog-types.png)

| Dialog | Repeated parts |
|---|---|
| Selection | Heading + list; optional right action panel |
| Context menu | Heading + button list; optional artwork and icon tray |
| Options | Heading + tiles + menu list + optional lower tray |
| Add-on settings | Category heading/list + settings heading/list/help + actions |
| Add-on information | Heading + icon/metadata/text body + actions |
| Plot | Artwork + heading/text body; text-only variation |
| Settings | Heading + settings rows + right action panel |
| Keyboard | Heading + text entry + key grid; language and suggestions on the right |
| Widget info | Optional artwork + heading + underlined switcher + text or related-item list |

## Selection

![Selection panel split into an 880 px list column and a 320 px action column.](images/dialog-design/selection.png)

Combines the [heading](#heading-and-close-control), [list body](#content-body-and-scrolling) and optional [action panel](#action-panels).

| Part | Arrangement |
|---|---|
| List column | **880 px wide**; **840 px** inset list area |
| With actions | Add **320 px** on the right; combined panel remains centred |
| List shift with actions | **160 px left** of its position without actions |

### Standard and detailed lists

![Standard 80 px rows and detailed 128 px rows within an 880 px list column, with 20 px side insets.](images/dialog-design/selection-rows.png)

| Variation | List area | Row height | Shared parts |
|---|---:|---:|---|
| Standard | 840 px wide | 80 px | Heading, body insets, optional actions |
| Detailed | 840 px wide | 128 px | Same arrangement; image and extra text within rows |

### Artwork preview

![Centred 1000 by 880 px preview panel with a 120 px header and a 920 by 680 px artwork fit area.](images/dialog-design/selection-preview.png)

| Part | Arrangement |
|---|---|
| Panel | **1000 × 880 px**, centred |
| Screen insets | Side edges **460 px** inward; top **100 px below screen top**, bottom **100 px above screen bottom** |
| Heading | Shared **120 px** band |
| Artwork | **920 × 680 px** fit area; **40 px** body insets; preserves proportions |

### View chooser

![A 1520 by 800 px view chooser with a centred 960 by 540 px preview and previous, current and next labels beneath it.](images/dialog-design/selection-views.png)

| Part | Arrangement |
|---|---|
| Panel | **1520 × 800 px**; shared heading |
| Carousel | Horizontal **1000 × 580 px** cells; partial neighbours at the sides |
| Preview | **960 × 540 px**; **20 px** cell insets |
| Preview anchors | Top **300 px below screen top**; bottom **240 px above screen bottom** |
| Navigation | **105 px high**; **40 px** side insets; bottom **135 px above screen bottom**, or **5 px below panel bottom** |
| Navigation areas | Previous/next **400 px** each; current label **640 px** |
| Arrows | **40 × 40 px** areas centred on navigation left/right edges |

### Video versions

![Version chooser split into a 560 px artwork column and 960 px list column with 160 px rows.](images/dialog-design/selection-versions.png)

Reuses the [artwork column](#artwork-beside-content) beside a heading and list body.

| Part | Arrangement |
|---|---|
| Panel | **1520 × 800 px** |
| Columns | **560 px artwork + 960 px list** |
| List area | **920 px wide** after body insets |
| Rows | **160 px high** |

## Context menu

![Expanded context menu with two 560 px columns and an optional 120 px tray inside the menu column.](images/dialog-design/context-menu.png)

| Variation | Composition |
|---|---|
| Compact | **560 px-wide** heading and button list; height follows row capacity |
| Expanded | **1120 × 800 px**; **560 px artwork + 560 px menu** |
| With icon tray | Reserve **120 px** at menu right; main buttons narrow from **520 px to 400 px** |

| Compact row capacity | Panel height | Top below screen top / bottom above screen bottom |
|---|---:|---:|
| 1 | 240 | 420 px each |
| 2 | 320 | 380 px each |
| 3 | 400 | 340 px each |
| 4 | 480 | 300 px each |
| 5 | 560 | 260 px each |
| 6 | 640 | 220 px each |
| 7 | 720 | 180 px each |
| 8 or more | 800 | 140 px each |

The icon tray can increase compact height beyond the main list's requirement.

## Options panel

![Tall 560 by 1000 px options panel with header, tiles, list and bottom tray.](images/dialog-design/options.png)

Combines the shared heading with tiles, a menu list and optional trays in one body.

| Part | Arrangement |
|---|---|
| Panel | **560 × 1000 px**; **40 px** from screen top, bottom and right |
| Heading centre / body top | **100 px / 160 px below screen top** |
| Body | **20 px** insets; tiles in **2, 3 or 4 columns** |
| Menu group | Starts **300 px below inset body top**; ends **100 px above screen bottom** |
| List top | **500 px below screen top**; **580 px** with the **80 px** playback tray |
| With bottom tray | List bottom **180 px above screen bottom**; divider **160 px above screen bottom** |

## Settings

![Standard settings dialog with an 880 px content column and 320 px action panel, showing a heading, divider and unfocused settings controls.](images/dialog-design/settings.png)

Combines the [heading and divider](#heading-divider-and-details), [settings controls](#settings-controls) and [action panel](#action-panels).

| Part | Arrangement |
|---|---|
| Panel | **1200 × 800 px**, centred |
| Columns | **880 px settings + 320 px actions** |
| Settings list | **840 px wide** after **20 px** body insets |
| Body state shown | Enabled, **unfocused** settings rows |
| Header separator | Plain line, or a contextual details line |
| Actions | Shared top-aligned stack; available actions vary by dialog |
| Add-on variation | Adds the category column and lower help band described below |

## Keyboard

![Keyboard dialog with a 1110 px entry-and-keys column and 320 px language-and-suggestions column. Five key rows use 80 px keys with 10 px gaps.](images/dialog-design/keyboard.png)

| Part | Arrangement |
|---|---|
| Panel | **1430 × 800 px**, centred |
| Columns | **1110 px entry/keys + 320 px language/suggestions** |
| Entry | **1070 × 80 px**, at the inset body top; centred `font_midi`, **Inter Regular 32 px** |
| Key grid | Five bottom-aligned rows; **80 × 80 px** character keys, **10 px** horizontal and vertical gaps |
| Key focus | Circular **80 px** highlight; wider space key uses a capsule |
| Space key | **260 × 80 px** |
| Symbols | Font Awesome: `font_midi_iconic` **34 px**; shift/caps/symbol controls use `font_main_iconic` **30 px** |
| Right column | Language action at top; suggestions below a separator, starting **140 px below panel top** |

## Add-on settings

![Settings panel with columns 320, 880 and 320 px wide and an 80 px help band.](images/dialog-design/addon-settings.png)

Two heading-and-list columns combine with the [shared action panel](#action-panels).

| Part | Arrangement |
|---|---|
| Columns | **320 px categories + 880 px settings + 320 px actions** |
| Categories | **280 px-wide** controls after insets |
| Settings | **840 px-wide** list after insets |
| Help band | **80 px** below settings list |
| Settings list bottom | **240 px above screen bottom** |
| Action column right edge | **200 px inward from screen right** |

## Add-on information

![Information panel with a 1200 px content column, 320 px action column, 220 px icon and a 40 px metadata gap.](images/dialog-design/addon-info.png)

A heading and text body combine with the [shared action panel](#action-panels). Icon and metadata sit inside the information body.

| Part | Arrangement |
|---|---|
| Columns | **1200 px information + 320 px actions** |
| Body content | **1120 px wide** after text insets |
| Icon | **220 × 220 px** |
| Metadata | Starts **260 px right of icon left edge**; **40 px** gap after icon |
| Metadata lines | **40 px high**; **20 px** gaps |
| Body blocks | **20 px** gaps; description/news headings add **40 px** top offset |

## Plot and artwork

![Plot panel with 560 px artwork and 960 px text columns; the poster and text are separated by 80 px.](images/dialog-design/plot.png)

Combines the [artwork column](#artwork-beside-content) with the shared heading and text body. Version selection substitutes a list for the text body.

| Variation or anchor | Arrangement |
|---|---|
| With artwork | **560 px artwork + 960 px text**; **880 px-wide** text area |
| Text-only | **1200 px panel**; **1120 px-wide** text area |
| Extra subheading | Reserve **60 px** above text |
| Poster top | **180 px below screen top** |
| Poster bottom | **180 px above screen bottom** |
| Text bottom alignment guide | **180 px above screen bottom**, aligned with poster bottom |
| Actual text-box bottom | **170 px above screen bottom**; extends **10 px below** the guide for font metrics |

## Widget info and switcher

![Widget information dialog with artwork, a heading, an underlined switcher and a text body. Info is selected and underlined; Cast and Crew are subdued.](images/dialog-design/widget-info.png)

Reuses the plot dialog's artwork and text patterns. The switcher replaces the plain heading divider when related information is available.

| Part | Arrangement |
|---|---|
| With artwork | **1520 × 800 px** panel; **560 px artwork + 960 px content** |
| Without artwork | **1200 × 800 px** panel; heading and text body |
| Switcher band | Extends **60 px below** the usual **120 px heading** |
| Switcher controls | Horizontal, content-sized labels; **40 px** side insets and **40 px gaps** |
| Label font | `font_main_bold`, **Inter Bold 28 px** |
| Label area | **55 px high**; its bottom edge extends **5 px below** the switcher band's lower edge |
| Selected / focused state | Underline and stronger label emphasis; inactive labels are subdued |
| Content modes | Info text or related lists such as Cast, Crew, Movies and TV Shows; available modes vary by item |
| Body | Starts **60 px lower** to allow for switcher; retains **40 px** text alignment guides or **20 px** list insets |

### Widget info lists

![Widget info with Cast selected: 80 px media rows have 50 px circular thumbnails and two labels. The second row is focused with a capsule highlight; an enlarged detail shows the row layout.](images/dialog-design/widget-info-list.png)

Related modes use media rows with circular artwork and compact text, rather than the standard selection list's checkmark layout.

| Part | Media-row layout |
|---|---|
| Row | **80 px high**; repeats below the switcher |
| Thumbnail | **50 × 50 px** circular area, vertically centred; left edge **20 px inside row** |
| Labels | Start **100 px from row left edge**, **30 px after thumbnail right edge** |
| Primary label | `font_mini_bold`, **Inter Bold 24 px**; centre **24 px below row top** |
| Secondary label | `font_tiny`, **Inter Regular 21 px**; centre **25 px above row bottom** |
| Focus | **80 px-high** capsule highlight ending **20 px inside row right edge**; both labels gain focus emphasis |
| Contextual details | Related media can add year/rating details on the right; cast/crew rows show name and role |
| List area | **20 px** insets below the switcher; retains the body scrollbar |

[Viewtype positioning](Design-Guide-Viewtype-Positioning) · [Item Layouts](Item-Layouts)
