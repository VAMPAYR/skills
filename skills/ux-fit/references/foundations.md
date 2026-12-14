# Foundations

Perceptual, cognitive, and interaction rules with real values and stated boundaries. Load this file at Step 4, before deriving type, color, spacing, hierarchy, or motion. Turn these rules into product-specific tokens with references/craft.md.

Nothing here overrides the Design Brief. A foundation states what the medium and the human body allow; the brief states what this product needs. When the two disagree, record the deviation and the reason.

## How to read an entry

Every entry carries four parts:

- **Rule.** The instruction.
- **Value.** The number or range, with a tag.
- **Binds.** The conditions under which the rule applies.
- **Fails.** The conditions under which the rule stops applying, or produces a worse result.

Value tags:

- `constant` - a published accessibility standard or a platform-published minimum. Do not tune it. Cite it by criterion number in the System spec.
- `working default` - a starting value the designer tunes against the brief. Each carries its basis: tested practice, practitioner claim, or opinion.

Success criteria are written as `SC <number> (<level>)`. All references are to WCAG 2.2.

---

## 1. Contrast and color perception

### 1.1 Text contrast

- **Rule.** Every text and background pairing meets a stated minimum contrast ratio. State the measured ratio for each pairing in the System spec; do not assert compliance without the number.
- **Value.** `constant` SC 1.4.3 (AA): 4.5:1 for body text, 3:1 for large text. Large text means 18 point or larger, or 14 point bold or larger, which corresponds to about 24 CSS pixels and about 18.66 CSS pixels bold. SC 1.4.6 (AAA) raises the same pairings to 7:1 and 4.5:1.
- **Binds.** All text and images of text.
- **Fails.** The criterion names narrow exemptions: text in an inactive control, pure decoration, text that forms part of a larger picture, and logotypes. An exemption is a reason to state the ratio and label it exempt, never a reason to skip the measurement. Target AAA when the brief reports low-light use, older users, small text held below the working default, or sustained reading.

### 1.2 Non-text contrast

- **Rule.** Any visual boundary that identifies a control, or a graphic that carries information, meets a minimum ratio against what sits next to it.
- **Value.** `constant` SC 1.4.11 (AA): 3:1 against adjacent colors.
- **Binds.** Control outlines, the fill of a filled control against the page behind it, checkbox and radio marks, chart series, status dots, focus indicators, and icons that carry meaning without a text label.
- **Fails.** Purely decorative rules, dividers, and background textures are exempt because they carry no information. A subtle divider below 3:1 is legitimate only while it never becomes the sole indicator of a control or a state.

### 1.3 Focus visibility

- **Rule.** Keyboard focus is always visible, never obscured, and distinguishable on every surface it can land on.
- **Value.** `constant` SC 2.4.7 (AA) requires a visible focus indicator; SC 2.4.11 (AA) requires that focused elements are not entirely hidden by author content such as sticky headers or cookie bars; SC 2.4.13 (AAA) sets a reference indicator of at least a 2 CSS pixel perimeter with at least 3:1 change of contrast.
- **Binds.** Every interactive element, in every theme.
- **Fails.** A single-color ring frequently cannot clear 3:1 against both a light surface and a dark filled control, although a middle-lightness color can pass both pairings on some palettes. The two-tone ring, a light inner stroke with a dark outer stroke, is the robust default for variable grounds, and measurement against every actual adjacent color decides.

### 1.4 Color vision deficiency

- **Rule.** Never encode meaning in hue alone. Every state carried by color also carries a second channel: text, an icon, a shape, a position, or a pattern.
- **Value.** `constant` SC 1.4.1 (A): color is not the only visual means of conveying information, indicating an action, prompting a response, or distinguishing an element.
- **Binds.** Status, validation, chart series, required fields, selection, diffs, availability, priority, and severity.
- **Fails.** Reduced red-green discrimination is the most common form, so the red-versus-green pairing used for negative-versus-positive is the highest-risk encoding in interface work. Reduced blue-yellow discrimination is rarer. Complete absence of color perception is rarest. Three checks catch nearly all of it: render the screen in grayscale and confirm every state is still readable; confirm that no two adjacent chart series differ by hue alone; confirm that removing all color leaves each control identifiable.

### 1.5 Lightness carries more than hue

- **Rule.** Separate elements by lightness first, hue second, saturation last.
- **Value.** `working default: tested practice` Design the neutral ramp before choosing an accent, and confirm the hierarchy reads in grayscale.
- **Binds.** All surface, border, and text systems.
- **Fails.** Products whose content is user color, such as medical imaging, photo editing, print proofing, or paint selection, need neutral surfaces that do not tint the content. Give those products a hue-free neutral ramp even when the brand suggests a cast.

---

## 2. Type legibility

### 2.1 Body size

- **Rule.** Set body size from reading distance, audience, and duration, then hold it.
- **Value.** `working default: practitioner claim` 16 CSS pixels for general audiences on screens at arm's length. 17 to 19 for reading-heavy products, older audiences, or low-light use. A floor of 14 for dense expert tools, allowed only with a stated reason in the System spec. Below 14, treat the text as a label, never as reading matter.
- **Binds.** Body copy, form values, table cells, and any text a user reads rather than scans.
- **Fails.** Nominal size does not predict apparent size. A typeface with a large x-height, the height of a lowercase letter without ascenders, reads larger than one with a small x-height at the same nominal value. Compare candidates side by side at the intended size before fixing the base.

### 2.2 Line length

- **Rule.** Cap the measure, the number of characters per line, on every text container.
- **Value.** `working default: tested practice` 45 to 75 characters for continuous prose, with 66 a common target. 35 to 50 for narrow columns and sidebars. Up to 90 is tolerable for short scanned text such as table cells and list rows.
- **Binds.** Paragraph text, help text, article bodies, and any container that can grow with the viewport.
- **Fails.** The rule applies to reading, not to data. Table columns and code blocks follow their content and gain horizontal scrolling instead of wrapping. Very short measures below about 35 characters break word spacing and increase the return-sweep cost.

### 2.3 Line height

- **Rule.** Scale line height inversely with type size and directly with measure.
- **Value.** `working default: tested practice` 1.4 to 1.6 for body text. 1.1 to 1.25 for display and large headings. 1.6 to 1.8 for long-form reading, wide measures, or low-contrast settings. `constant` SC 1.4.12 (AA) requires that content survives user-applied spacing of 1.5 line height, 2x font size below paragraphs, 0.12x letter spacing, and 0.16x word spacing without loss of content or function.
- **Binds.** All text.
- **Fails.** Fixed-height containers break under the SC 1.4.12 user override. Build text containers that grow.

### 2.4 Case, weight, and tracking

- **Rule.** Reserve all-capitals for short labels; add tracking when using it. Keep body weight at or above regular.
- **Value.** `working default: practitioner claim` 0.02 to 0.08 em tracking on all-capitals labels; no positive tracking on body text; slight negative tracking, -0.01 to -0.02 em, on large display sizes.
- **Binds.** Section labels, overlines, buttons, and table headers.
- **Fails.** All-capitals removes the word-shape cue that supports fast recognition, so it slows reading in extended runs. Light weights below regular lose stroke definition at body size, and on dark grounds they bloom and thicken visually; step one weight down on dark themes rather than up.

---

## 3. Touch and pointer targets

### 3.1 Minimum target size

- **Rule.** Every interactive target meets a minimum hit area, independent of the size of its visible icon or label.
- **Value.** `constant` SC 2.5.8 (AA): 24 by 24 CSS pixels. SC 2.5.5 (AAA): 44 by 44 CSS pixels. `working default: platform convention` Major mobile platforms specify 44 to 48 device-independent units for primary touch targets.
- **Binds.** All pointer and touch inputs.
- **Fails.** SC 2.5.8 names five exceptions, the useful one being spacing: an undersized target passes when a 24 pixel circle centered on it does not overlap the circle of any neighbor. The others cover an equivalent control elsewhere on the page, inline links inside a sentence, controls whose size the user agent sets, and cases where the presentation is essential or legally required. Treat every exception as a decision to record, never as a default.

### 3.2 Target spacing and destructive neighbors

- **Rule.** Separate adjacent targets, and separate destructive actions from routine ones.
- **Value.** `working default: practitioner claim` 8 pixels minimum between adjacent targets; 16 or more, or a different region entirely, between a destructive action and a frequent one.
- **Binds.** Toolbars, row action clusters, dialog footers, and menus.
- **Fails.** Dense expert tools accept tighter clusters when the same expert repeats the same motion thousands of times, since motor memory replaces visual acquisition. That allowance never extends to irreversible actions.

### 3.3 Pointer and touch are different input models

- **Rule.** Never place required information or a required action behind hover alone.
- **Value.** `constant` SC 1.4.13 (AA): content shown on hover or focus is dismissible, hoverable, and persistent.
- **Binds.** Tooltips, row action reveals, dropdown previews, and truncated text expansion.
- **Fails.** Touch has no hover state, and a stylus or a trackpad sits between the two models. When a product is desktop-only and the brief confirms it, hover reveals may carry secondary affordances, never the primary path.

---

## 4. Spatial organization

### 4.1 Proximity groups before anything else

- **Rule.** Express grouping with space before drawing a border or a background.
- **Value.** `working default: tested practice` Keep the gap inside a group at most half the gap between groups. A 1:2 ratio is the floor; 1:3 reads more clearly.
- **Binds.** Forms, settings, cards, and lists.
- **Fails.** When the container must survive being placed next to unknown content, such as a widget in a third-party page, a border becomes load-bearing. Add the border, keep the spacing ratio.

### 4.2 Alignment creates implied lines

- **Rule.** Align every element to something. An element that aligns to nothing reads as an error.
- **Value.** `working default: practitioner claim` Limit a screen to two or three vertical alignment lines.
- **Binds.** All layout.
- **Fails.** Optical alignment beats mathematical alignment for round shapes, punctuation, and icon-and-text pairs. Adjust by eye when the geometry disagrees with the perception.

### 4.3 Base-unit spacing grids

- **Rule.** Derive every spacing value from a single base unit.
- **Value.** `working default: tested practice` A base of 8 pixels with 4 pixel half-steps, producing a scale of 4, 8, 12, 16, 24, 32, 48, 64, 96. A base of 4 for dense expert tools.
- **Binds.** Padding, margin, gap, and component height.
- **Fails.** Multiples of a small even base work for three reasons: they render on whole device pixels at the common display scale factors, they let separate components align without coordination, and they cut the number of open decisions to a short list. The rule breaks for optical corrections, type baselines, and border widths, where a 1 or 2 pixel value that violates the grid is correct.

### 4.4 Column grids follow content

- **Rule.** Choose column count from the content shape, not from convention.
- **Value.** `working default: opinion` No default column count. Derive it in references/craft.md from the content types in B1.
- **Binds.** Page and view layout.
- **Fails.** A shared component library across many teams gains more from one agreed grid than from a per-page fit. When that is the case, record it as a constraint under B5.

---

## 5. Attention and hierarchy

### 5.1 The levers

- **Rule.** Build hierarchy from five levers in this order of reliability: position, size, weight, contrast, isolation. Treat hue as a sixth lever that never works alone.
- **Value.** `working default: tested practice` Use at most three levers per level of hierarchy. More than three produces noise, each element shouting past the last.
- **Binds.** Every view.
- **Fails.** Isolation, giving an element empty space no other element receives, is the strongest lever in a dense screen and the weakest in an already sparse one.

### 5.2 One primary action

- **Rule.** Give each view one visually dominant action; render every other action one step quieter.
- **Value.** `working default: practitioner claim` One filled action per view or per dialog; the rest as outline or text treatments.
- **Binds.** Forms, dialogs, empty states, and marketing pages.
- **Fails.** Two genuinely equal actions exist, most often in a fork such as approve versus reject in a review queue. Give those equal weight and separate them in space; do not manufacture a false hierarchy.

### 5.3 Scanning

- **Rule.** Place the most consequential item where the eye enters, and keep a strong left edge in left-to-right scripts.
- **Value.** `working default: tested practice` Stated qualitatively; no numeric target. Readers enter near the top-leading corner, move along the first strong horizontal band, then scan down the leading edge, sampling the first words of each line.
- **Binds.** Text-dense pages, dashboards, and lists.
- **Fails.** The pattern is a product of layout, not a law of vision. A strong image, a color field, a moving element, or a face redirects entry. Right-to-left scripts mirror the pattern. Expert users of a familiar tool skip scanning entirely and go straight to a remembered position, which is why stable placement matters more than optimal placement in tools used daily.

### 5.4 Type scale separation

- **Rule.** Make adjacent hierarchy levels clearly different.
- **Value.** `working default: tested practice` A step ratio of at least 1.2 between adjacent levels when size is the only differentiator; smaller steps are acceptable when weight or color also changes.
- **Binds.** Headings, labels, and body.
- **Fails.** Deep hierarchies of six or more levels cannot hold a large ratio without an absurd top. Reduce the ratio and carry the difference in weight, case, and color instead.

---

## 6. Memory and load

### 6.1 Recognition over recall

- **Rule.** Show the options; do not require the user to remember them. Keep prior input visible and reusable.
- **Value.** `constant` SC 3.3.7 (A): information the user already entered in the same process is auto-populated or available to select, except where re-entry is required for security or where the earlier information is no longer valid.
- **Binds.** Multi-step flows, search, filters, command entry, and any repeated task.
- **Fails.** Expert tools used many times a day benefit from recall paths, such as keyboard commands and typed syntax, because recall is faster than scanning once the item is memorized. Offer both: a visible path for learning and a recall path for speed.

### 6.2 Chunking and holding capacity

- **Rule.** Group related items so the user holds groups instead of items, and never require the user to carry information from one screen to the next.
- **Value.** `working default: tested practice` No fixed item count. The commonly cited small-number limits for short-term holding vary with the material, the user's expertise, and how well the items form chunks; they are approximations, not design constants. Use the qualitative rule instead: reduce what must be held at once, and put on screen anything the next decision depends on.
- **Binds.** Menus, comparison tasks, forms split across steps, and confirmation dialogs.
- **Fails.** The rule does not cap list or menu length. A sorted list of 200 countries is easy because the user searches rather than remembers. Length hurts only when the user must compare or hold the items.

### 6.3 Progressive disclosure

- **Rule.** Put the common path in the default view and place the rest one deliberate action away.
- **Value.** `working default: practitioner claim` Design the default view for the task the brief names most frequent in B1 and B2; everything else goes behind a labeled control.
- **Binds.** Settings, filters, advanced forms, and admin surfaces.
- **Fails.** Hiding a control that a majority needs converts a visible cost into a hidden one, and hidden costs are harder to detect in support data. When usage evidence in B8 shows heavy use of an advanced control, promote it.

### 6.4 Defaults carry the most weight

- **Rule.** Treat every default as a decision with the widest reach in the product, and justify it against the brief.
- **Value.** `working default: tested practice` Most users keep the shipped default. Set defaults to the safe option wherever the action is irreversible, costly, or affects other people.
- **Binds.** Toggles, permission scopes, notification settings, sharing visibility, retention, and any preselected option.
- **Fails.** A default that serves the business against the user's interest is a dark pattern, regardless of how it is labeled. See references/anti-generic.md.

---

## 7. Interaction physics

### 7.1 Target acquisition

- **Rule.** Make frequent targets larger and closer to where the pointer already is.
- **Value.** `constant` The law of target acquisition states that the time to point at a target grows with the distance to it and shrinks as the target grows. The relationship is logarithmic in the ratio of distance to target size, so the first increase in size returns the largest gain and each further increase returns less than the one before.
- **Binds.** Pointer input, and touch to a lesser degree.
- **Fails.** The relationship models a single aimed movement. It does not model keyboard use, search-then-select, or a memorized gesture. It says nothing about whether the user can find the target, which is a separate and usually larger problem.

### 7.2 Screen edges and corners

- **Rule.** Anchor high-frequency controls to a screen edge or corner when the pointer cannot pass beyond it.
- **Value.** `working default: tested practice` An edge-clamped target behaves as though it extends without limit in that direction, so it is acquired faster than a free-floating target of the same visible size.
- **Binds.** Desktop applications that own the full screen, and system-level chrome.
- **Fails.** The effect disappears in three common cases: touch input, where nothing clamps the finger; a windowed application whose edge is not the screen edge; and a browser page, where the viewport edge sits inside browser chrome. Do not claim the benefit for a web page in a windowed browser.

### 7.3 Choice count

- **Rule.** Shorten the list of alternatives when the user must weigh each one.
- **Value.** `constant` The law of choice count states that decision time grows with the number of alternatives the user must consider, growing logarithmically rather than in proportion.
- **Binds.** Unfamiliar option sets, unordered lists, and first-run decisions.
- **Fails.** It stops applying to familiar, ordered, or well-grouped sets, because the user jumps to a known position instead of evaluating each item. Splitting one long ordered menu into nested submenus usually costs more than it saves, since it adds navigation steps to a scan that was already fast. It also fails when the items differ in kind: five unlike options can be harder than twenty alike ones.

---

## 8. Feedback and time

### 8.1 Response budgets

- **Rule.** Match the feedback treatment to the expected wait, and always acknowledge input immediately.
- **Value.** `working default: practitioner claim` Three long-established thresholds: about 0.1 second for a response to feel instant and preserve the sense of direct manipulation; about 1 second to keep the user's train of thought, with the delay noticed but tolerated; about 10 seconds as the limit of attention on one task, past which the user turns away and needs a way to return.
- **Binds.** Every action that triggers work.
- **Fails.** The thresholds describe perception, not infrastructure. A product whose realistic floor is 400 milliseconds does not gain from pretending otherwise; it gains from immediate local acknowledgment of the input while the real work continues.

### 8.2 What to show, by duration

- **Rule.** Choose the indicator from the duration and from whether the resulting layout is known.
- **Value.** `working default: practitioner claim`
  - Under about 100 milliseconds: show nothing beyond the control's own pressed state. An indicator that appears and vanishes reads as a flicker and looks like a defect.
  - 100 milliseconds to 1 second: change the state of the control that was activated. No page-level indicator.
  - 1 to 10 seconds: show a determinate progress indicator when progress is measurable; show a skeleton when the resulting layout is known and stable; show an indeterminate indicator only when neither holds.
  - Over 10 seconds: show progress, name the current phase, and let the user leave and be notified.
- **Binds.** Loading, saving, uploading, and generation.
- **Fails.** A skeleton that does not match the final layout is worse than a plain indicator, because it promises a shape and then shifts. Determinate progress that stalls or jumps backward damages trust more than an indeterminate indicator would.

### 8.3 Optimistic response

- **Rule.** Apply the result locally before the server confirms it, when failure is rare and reversal is cheap.
- **Value.** `working default: practitioner claim` Reserve it for idempotent, low-cost, reversible actions such as marking read, reordering, or toggling a local preference.
- **Binds.** High-frequency interactions where the round trip is the dominant cost.
- **Fails.** Never apply it to money movement, destructive actions, or anything the user would report to someone else as done. A reversal after the user has moved on produces a worse failure than the wait would have.

### 8.4 Time limits

- **Rule.** Avoid time limits; when a limit is unavoidable, let the user extend it.
- **Value.** `constant` SC 2.2.1 (A): the user can turn off, adjust, or extend the limit, with a warning of at least 20 seconds and the ability to extend at least ten times, except for real-time events, essential limits, and limits over 20 hours.
- **Binds.** Sessions, holds, reservations, and timed forms.
- **Fails.** Real-time events such as an auction close are excepted, as are limits where extending would invalidate the activity.

---

## 9. Motion

### 9.1 Duration by distance and size

- **Rule.** Set duration from how far and how large the moving element is, never from how important it is.
- **Value.** `working default: tested practice` Small elements over short distances, such as a toggle or an icon: 100 to 200 milliseconds. Medium elements or medium travel, such as a menu or a card: 200 to 300. Large surfaces crossing the viewport, such as a full-screen panel: 300 to 500. Above about 500 milliseconds a routine interaction reads as slow.
- **Binds.** All interface transitions.
- **Fails.** Motion that carries meaning, such as an element expanding to show where a new view came from, may run at the long end of its band. Decorative motion always runs at the short end or is cut.

### 9.2 Easing selection

- **Rule.** Choose easing from the direction of the transition.
- **Value.** `working default: tested practice` Entering elements decelerate, arriving softly. Exiting elements accelerate away and may take 20 to 30 percent less time than the matching entrance, since the user has already moved on. Elements moving between two on-screen positions use a symmetric curve that eases in and out. Linear motion is correct only for continuous mechanical indicators such as a progress bar or a rotating indicator.
- **Binds.** All transitions.
- **Fails.** Overshoot and spring curves suit playful registers and small elements. They are wrong for error states, destructive confirmations, data updates, and any clinical or financial context, where they read as unserious.

### 9.3 Reduced motion is mandatory

- **Rule.** Every animation ships with a reduced-motion variant. Honor the reduced-motion user preference.
- **Value.** `constant` The reduced-motion preference media query is part of the platform, and SC 2.3.3 (AAA) requires that interaction-triggered motion animation can be disabled unless the motion is essential. SC 2.2.2 (A) requires a pause, stop, or hide control for automatic motion that runs longer than 5 seconds alongside other content. SC 2.3.1 (A) forbids more than three flashes in any one-second period.
- **Binds.** Every animation, without exception.
- **Fails.** Reduced motion removes the transit, never the state change. Replace movement with an opacity change of 100 to 150 milliseconds so the change remains perceptible. Motion that carries essential information, such as a progress indicator, stays; reduce its amplitude instead of removing it.

### 9.4 Vestibular risk ranking

- **Rule.** Rank motion by risk and cut the highest-risk kinds first.
- **Value.** `working default: tested practice` Highest risk: large-area movement, parallax where layers move at different rates, zoom that scales the whole view, spinning, and continuous background motion. Lower risk: opacity changes, small movements under about 8 pixels, and color transitions.
- **Binds.** Any product with an audience wider than a controlled expert group.
- **Fails.** No exception. A product may keep a high-risk effect as its default only when the reduced-motion variant removes it completely.

---

## 10. Error handling hierarchy

### 10.1 The five levels, in order

Apply the cheapest level that works. Reaching for a message first is the most common failure in error design.

1. **Prevent.** Remove the possibility. Do not offer a date that cannot be booked; do not enable submit until the form can succeed, provided the reason is visible.
2. **Constrain.** Restrict the input to valid values with pickers, steppers, masks, and typed fields. Accept generous input formats and normalize them rather than rejecting them.
3. **Confirm.** Interrupt before the action. Reserve confirmation for irreversible or costly actions; routine confirmations train the user to dismiss without reading, which destroys the protection where it matters.
4. **Undo.** Prefer undo to confirmation for anything reversible. State the window, keep the control visible for its full duration, and make the undo itself instant.
5. **Message.** The last level, used when the first four could not apply.

- **Value.** `constant` SC 3.3.4 (AA): for actions with legal, financial, or data consequences, the action is reversible, the input is checked with a chance to correct, or the user can review and confirm before committing. SC 3.3.1 (A): errors are identified in text. SC 3.3.3 (AA): a correction is suggested when one is known.
- **Binds.** Every destructive, costly, or irreversible path.
- **Fails.** Confirmation and undo are alternatives, not a pair. Requiring both for the same action doubles the cost of routine work.

### 10.2 Error message anatomy

Every message carries these parts, in this order:

1. **What happened**, in the user's terms and in plain language.
2. **Where**, placed adjacent to the field or object at fault, rather than in a page-level banner alone. When both are needed, the banner names the count and links to the first.
3. **Why**, only when the reason changes what the user does next.
4. **What to do next**, as a specific action rather than a restatement of the problem.
5. **A way out**, such as retry, an alternative path, or a support reference that includes a code the user can quote.

Rules that never vary: do not blame the user; do not show a raw error code as the entire message; do not use color as the only signal; keep the user's entered data.

### 10.3 Validation timing

- **Rule.** Validate at the moment the user can act on the result.
- **Value.** `working default: practitioner claim` Format and syntax on blur, after the user leaves the field. Cross-field and server rules on submit. Live validation only for a constraint the user can see approaching, such as a character count or a password rule checklist. Never mark a field invalid before the user has finished a first attempt at it.
- **Binds.** All forms.
- **Fails.** A field with a cheap and instant remote check, such as availability of a name, may validate on a pause in typing. Keep the message non-blocking until submit.

---

## 11. State completeness

Every view that can display data has five states. A design that specifies only the ideal state is incomplete, and the missing states are where products fail in real use.

| State | What it covers | The rule |
| --- | --- | --- |
| Empty | Nothing yet, and nothing found | Separate the two. First-run empty teaches the product and offers the first action. Filtered-to-nothing explains which filter excluded the results and offers to clear it. |
| Loading | First load, refresh of existing data, and loading more | Use the duration rules in section 8.2. A refresh keeps existing content visible; only a first load may show a skeleton. |
| Partial | Some data present, some missing, stale, or degraded | Show what is available, mark what is missing at the point it is missing, and never show a partial result as though it were complete. |
| Error | Recoverable and terminal | State which one it is. A recoverable error offers a retry that does not lose entered data. A terminal error offers a way out. |
| Ideal | The state the design was drawn for | Draw this last, or draw it first and immediately test the other four against it. |

Two further states apply in specific products, and the brief decides:

- **Overflow.** More content than the layout anticipated: a long name, 400 rows, a 12-item breadcrumb, a translated string 40 percent longer than the source. Specify the truncation, wrap, or scroll behavior for every text container.
- **Permission denied.** The user is authenticated but not authorized. State what access is missing and who grants it; do not present it as a generic failure.

Design order that catches the most defects: empty, then error, then partial, then loading, then ideal. Drawing the ideal state first produces layouts the other four cannot fit into.
