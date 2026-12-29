# Violet application design language

Violet gives the work area a quiet charcoal background, gives controls a clear physical edge, and lets a few carefully modelled objects carry the identity of each application. A user should be able to tell **where they are, what is selected and what will happen next** without moving the pointer.

Use this guide for desktop applications, settings windows, utilities and Plasma widgets. The [native Qt example](src/native_preview.py) is the reference for window structure. [src/theme.py](src/theme.py) defines the shipped colours and frames. The layout measurements below are starting points for new designs. Follow the user's font, scale, accessibility and window manager settings.

![Native Violet file browser with navigation, location, search, selected place, selected object and status](docs/reference/native.png)

In this window, **Applications** is the current place. **Dolphin** is the selected object. The status line confirms both the selection and the number of results. The folder stays recognisable because selection changes the label, leaving the artwork intact.

## 1. Start with the work

Sketch the window in greyscale first. Place the content, give it a stable origin and put frequent actions beside the things they affect. Add violet for state. Add physical detail where it helps someone recognise an object or read an instrument.

| Application | Give the most space to | Keep close at hand | When space runs out |
| --- | --- | --- | --- |
| Browser or library | Files, tracks or search results | Location, search, view mode and selection count | Collapse places into a labelled menu. Preserve the path and search. |
| Editor | Document or canvas | Open, save, undo and relevant tools | Hide inspectors before reducing the canvas. Keep unsaved state visible. |
| Settings | A labelled column of controls with short explanations | Current category, defaults and save behaviour | Stack labels above fields. Keep the acknowledgement or apply action reachable. |
| Instrument or widget | The reading, time or playing item | Its units, mode and essential controls | Drop secondary readings first. Offer a larger view for detailed interaction. |

**Use one main surface.** Group related controls with alignment, a gap or a single rule. Avoid a stack of individually framed cards. A docked inspector can have a divider and its own title. It rarely needs another toolbar, shadow and outer bevel.

**Keep ornament in the right place.** Cherry Terrace uses violet stone, brass inlay and flowering trees across an open landscape. Keep that detail on the [desktop](wallpapers/cherry-terrace.png). Application backgrounds stay opaque and flat. A photograph, album cover, gauge or rendered icon can be rich in colour and material.

## 2. Build the window

Let the window manager draw the outer frame. Use a centred, concise title such as **Notes.txt — Violet Editor**. Show modified state through the toolkit's document-modified convention. Keep the title bar the same tone as the window. Respect the configured order and placement of window buttons.

| Region | Behaviour |
| --- | --- |
| Menu and toolbar | Group navigation, location, view controls and search in that order for a browser. Use one separator between distinct groups. Put less common actions in menus with visible shortcuts. |
| Places | Keep a stable order and one current location. Align icon and label baselines. Let the user resize or hide the pane. |
| Work area | Give lists, grids and canvases the darkest large surface. Keep the same selection and scroll anchor when switching views. |
| Inspector | Keep edits beside their preview. If nothing is selected, explain what can be inspected. |
| Status line | Show scope, selection, counts and background activity. Put a validation error next to the field that needs attention. |

### Spacing and scale

Use logical pixels for layout, points for type and device pixels for the final raster. Prefer the native toolkit's metrics when it supplies the control.

| Starting measure | Use |
| --- | --- |
| 4 px | Gap inside an icon and label pair, or between related toolbar controls |
| 8 px | Space between related fields or command groups |
| 12–16 px | Window content inset and separation of sections |
| 28–32 px | Starting height for compact rows and controls. Grow to fit the font, focus indicator and padding. |
| 32 px | Toolbar artwork in the native example. The button's clickable area extends beyond the image. |
| 200–220 px | Initial places pane at normal scale. Let longer translations and user resizing change it. |

The [native example](src/native_preview.py) uses 30 px place icons, 126 px grid artwork and 172 × 177 px cells. Treat these as one tested composition. For a smaller window, reduce columns and move secondary tools to overflow before shrinking labels. Preserve the item under focus during reflow.

## 3. Choose colours by role

Use the active system palette for native controls. These sRGB values describe Violet at its default settings. The same colour can have a different job on another surface.

| Surface or cue | Colour | Where to use it |
| --- | --- | --- |
| Window and header | `#42434c` | Frame, menu, toolbar and status area |
| Secondary surface | `#32333c` | Places, sidebar or inspector background |
| View | `#202127` | Main work area |
| Alternate view | `#292a33` | Optional alternating rows in dense tables |
| Inset | `#1b1b21` | Text entry, recessed wells and tooltips |
| Button | `#676873` | Raised command face |
| Selection | `#7532db` | Current item, selected text and progress fill |
| Keyboard focus | `#a378ff` | Visible outline on a dark surround |
| Hover | `#c3a2ff` | Restrained edge or underline on a pointed-at control |
| Main text | `#f5f4fa` | Labels and content on dark surfaces |
| Secondary text | `#bdbfcb` | Metadata or supporting text on dark surfaces |
| Bright text | `#ffffff` | Selected text, button text and active title |
| Link | `#d4baff` | Underlined navigation within content |
| Negative | `#ff9685` | Error with a reason and a recovery action |
| Positive | `#8fe0bc` | Confirmed result with a word or symbol |
| Neutral | `#ffecb3` | Attention or pending state with an explanation |

The solid desktop fallback is `#251b3b`. The dock shelf is `#5e5c70`. Neither is a general-purpose panel fill. Reserve brass, coloured enamel and polished metal for objects and meaningful instrument markings.

**Contrast matters at the boundary.** White on the violet selection measures 6.49 to 1. The focus colour against the window measures 3.13 to 1, but against the button face it measures only 1.76 to 1. Draw the focus ring outside the button with a dark gap. A selected item with focus still needs both cues. On bright faces use the palette's appropriate foreground role.

### Edges and depth

Light falls from the upper left. Use the native frame as the reference for depth. The panel and square caption buttons have two steps. Interior separators have one thin line. Keep corners square.

| Edge | Outer line | Inner line |
| --- | --- | --- |
| Top and left | `#a2a3af` | `#696a77` |
| Bottom and right | `#0c0c13` | `#272831` |

Reverse the light and dark edges for a pressed surface. An entry field stays inset when it gains focus. Draw its focus indicator separately. Avoid glossy gradients, blurred shadows, pills and brushed textures on general controls.

![Native Violet panel showing stepped frame edges](docs/reference/panel.png)

## 4. Type and wording

Use KDE font roles. The workstation reference uses **Hack 12 pt** for ordinary labels and toolbars, **Hack 11 pt** for menus, small and fixed text, and **OCR-A 16 pt** for the active window title. Reserve the display face for titles. Use weight and spacing to distinguish section headings. Prefer the configured fallback for missing glyphs.

* Use sentence case and specific verbs. **Remove city** explains more than **OK**. Add an ellipsis when the command requires another choice, as in **Export…**.
* Give every field a persistent label. A placeholder may illustrate an input. Keep units visible and align numeric values by their end or decimal point.
* Preserve extensions when shortening filenames. Show the full path on demand and expose the complete accessible name.
* Allow translated labels to wrap. Check wide monospace text, Arabic names mixed with times and paths, and right-to-left layouts. Mirror directional navigation while keeping media symbols and printed artwork intact.

## 5. Communicate state

| State | Appearance and behaviour |
| --- | --- |
| Available | Raised face or recognisable toolbar action. Provide a name and shortcut where applicable. |
| Hovered | Highlight the edge without moving content. Leave keyboard focus where it is. |
| Focused | Draw a persistent outline around the keyboard target. Keep it visible on selected rows. |
| Pressed | Invert the bevel while held. Releasing outside cancels a normal button. |
| Checked | Retain an inset face and a check or other persistent mark. Expose checked state to assistive technology. |
| Selected | Fill the relevant row, text or grid label with violet and use white text. Keep the object and its colours legible. |
| Disabled | Use the toolkit's disabled palette, omit hover and explain prerequisites nearby if the reason is unclear. |
| Busy | Keep the affected content visible. Name the operation, show progress when measurable and offer cancellation when safe. |

### Controls and keyboard behaviour

Use a button for an action, a checkbox for an independent choice and radio buttons for one of a few mutually exclusive options. Use a labelled list or combo box for a longer set. Pair a slider with a readable value and keyboard adjustment. Tooltips can explain unfamiliar controls. They must never be the only way to discover an essential action.

Follow platform shortcuts. Tab moves between groups, arrows navigate within a list or radio group, Space toggles and Enter activates the current action. Escape dismisses a transient layer and returns focus to its invoker. Keep multi-selection conventions and provide a keyboard equivalent for drag operations. Use real semantic controls and label icon-only buttons. Announce meaningful changes without reading every progress tick.

**Search example.** Ctrl+F focuses Search. Typing filters the current location. Show the result count. If nothing matches, show **No tracks match “winter”** and **Clear search**. Restore the previous selection when clearing if it still exists. An empty library instead offers **Choose music folder…**. A failed scan keeps the chosen path and offers **Retry**.

### Dialogs and recovery

* Choose one settings model per surface. Apply reversible display choices immediately or collect changes behind **Apply** and **Cancel**. Make the behaviour clear before the first edit.
* For irreversible operations, name the affected item and consequence. Use **Delete recording** and **Cancel**. Give initial focus to the safe choice. Prefer undo for routine reversible changes.
* Preserve user input on failure. For example, **Couldn’t save Notes.txt. The folder is read-only.** Offer **Save as…**. Keep the unsaved document open.
* Keep motion brief and purposeful. A drag preview may show a new insertion point. An idle button stays still. Respect reduced motion and provide a static equivalent for animated feedback.

## 6. Violet in practice

| Example | What to carry into another application |
| --- | --- |
| [World Clock](plank-reloaded/violet/plasma/README.md) | The dial can use gold and violet to encode time. Keep the city, time and day difference readable as text. Separate the featured clock from editing the city list. |
| [Stereo](plank-reloaded/violet/plasma/README.md) | Give transport controls a stable position. Distinguish playing, selected and queued tracks even when the same row has all three states. A counter or labelled marker complements colour. |
| [Dock](plank-reloaded/violet/README.md) | Use a live model or reflection where it helps identify a launcher. In a normal window, use the static themed icon. Preserve the same identity across both. |

For **Qt and KDE**, use native actions, palette groups, font roles, standard dialogs and themed icon lookup. Let KWin own decorations. For **GTK**, request the same icon names and respect the installed widget style. Violet's GTK integration configures icons only. For **Plasma**, test the compact and expanded forms with the panel on each supported edge. For a **custom surface**, implement focus, keyboard traversal, text scaling and accessibility roles alongside drawing the controls.

## 7. Review before shipping

- [ ] Identify the primary task, current location, selection and keyboard target in one glance.
- [ ] At the smallest supported size and with larger system fonts, reach every action without clipping. Check normal, fractional and double scaling.
- [ ] Complete the main task with only the keyboard. Verify focus return, accessible names and an alternative to drag or hover.
- [ ] Exercise first launch, empty, no match, busy, success, failure, cancellation and reopening with saved preferences.
- [ ] Check long labels, bidirectional text, many items and one item. Cover colour cues and confirm that state remains understandable.
- [ ] Compare the result with the native window at normal desktop scale. Check the icon in the launcher, task manager, app window and dock.

## 8. Artwork and frames

Use [the original desktop study](preview/preview.png), the lower row of [the lighting comparison](preview/lighting.png) and [the device sheet](preview/devices.png) for direction. The [native window](docs/reference/native.png) and [panel](docs/reference/panel.png) take precedence for bevels. Violet combines the photographic miniatures of Snow Leopard with the compact, square controls of Windows 2000.

Preserve the forty objects in [src/approved.txt](src/approved.txt). Consult the [object sheet](docs/reference/objects.png) and the local catalogue generated by [src/catalogue.py](src/catalogue.py). Share aliases between launchers of one program and related controls.

Plasma hides borders that touch the screen edge. Draw the missing steps inside the centre element of the corresponding directional SVG prefix. Check both normal and solid panel artwork with the launcher visible.

### Objects

* Give each application a recognisable silhouette and a physical purpose. Use modern equipment where appropriate. Examples include a solar scientific calculator showing τ, an M.2 SSD, a digital clock and a CD jewel case. Use real key spacing and Programmer Dvorak legends on every keyboard.
* Model the side and back edges, joints and fasteners. Vary roughness, grain, reflections and relief with the material. Keep paper matte, metal directional and glass transmissive. The house has glazed, warmly lit windows and a proportionate panelled door. Use the same depth and finish for toolbar and sidebar icons.
* Use the machined silver Ubuntu Circle of Friends for Meta. Use colours and materials to suggest application identity. Build the object from its own geometry. Never mount an imported application logo on a disc, medallion or tile. Avoid gratuitous inscriptions.
* No creatures, animal silhouettes, mascots, faces or characters in any icon, including settings, crash reports, tiny badges and alternate states. Use a flamework globe for Firefox, a folded airmail plane for Telegram, a lightning-sealed envelope for Thunderbird, and a locked wallet for Sparrow. Emphasise the function even at 22 px. The Ubuntu launcher remains the explicit geometric brand mark.
* Use the opening of Emily Brontë’s *Wuthering Heights* on literary pages. Set enough type to read as a real page. Reserve the *Three Cheers for Sweet Revenge* reference and sculpted rose petals for the music collection. Leave unrelated equipment free of both references.

### Render and review

For icon renders, use the shared Blender Cycles setup in `src/studio.py`. Keep the interior HDR window light, broad key from upper left, cool rim, AgX contrast and transparent film. Keep up to eight bounces and adaptive sampling. Review reflections under daylight, especially on dark glass. Avoid a shared clear coat or global brightness filter.

Inspect masters against charcoal, then check 16, 22, 32, 48 and 128 px on the desktop. Preserve a clear outline, meaningful differences between neighbouring apps and a little transparent padding. Test pressed and inactive states and verify actual icon lookup by desktop ID. Keep installed files per user and preserve panel layout, keyboard settings and fonts.

### Toolkit coverage

Give each distinct graphical program a model, including standalone tools and hidden launchers. Check the desktop ID, icon field, executable name, window class and any tray variants against the same design. Where independent programs request a shared icon, use per-user launcher icon fields to distinguish them. Keep the commands, file associations and menu layout intact. Check the resulting names in both the PNG theme and the dock's mesh directory.

Keep GTK and KDE on Violet together. Inspect the actual icon name at the point of use, especially for PulseAudio streams, applets and System Settings modules. Multiple names for one function may share art. Give unrelated functions separate models even when their launchers originally reused an icon name. A toolkit requesting one name for several functions can display only one themed asset at that lookup.

Check an applet's named SVG elements as well as the freedesktop theme. Keep the battery gauge aligned across all eleven readings and verify the charging and unavailable overlays. Preserve signal strength and distinguish unlocked, secured, limited and disconnected states at panel scale. Test both the smallest GTK and KDE controls and a larger catalogue view.
