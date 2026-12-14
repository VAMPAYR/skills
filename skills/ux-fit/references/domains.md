# Domain playbooks

Six playbooks for the Step 5 domain pass. Each supplies the patterns that fit a risk profile, the failure modes that recur in it, the moves the skill declines, the generic template that gets applied to it, and the accessibility floor beneath it.

A playbook constrains and equips. It does not supply a direction. Direction still comes from B1 through B9; the playbook decides which patterns are admissible and which are refused.

## Matching rule

Read B3 for the field and the cost of error, and B2 for users and context. Then match.

1. Match by name when the product's field is one of the six below.
2. Otherwise match by risk profile in this order: worst credible harm and its reversibility first, then dominant error cost, then expertise and frequency, then attention conditions. Earlier questions outrank later ones.
3. When a product spans domains, blend.
4. Apply a matched playbook by walking its rules and marking each applicable or not applicable with a reason; a playbook is a rule set to walk, never a block to adopt unexamined.
5. Record every deviation from an applicable rule.

### Risk profile axes

| Axis | Clinical and safety-critical | Trust-sensitive personal | Data-dense enterprise | Consumer commerce | Developer and professional tools | Games and entertainment |
| --- | --- | --- | --- | --- | --- | --- |
| Reversibility of the primary action | often irreversible in the physical world | disclosure is irreversible | reversible, expensive in time | financially reversible | reversible with effort | reversible by design |
| Dominant error cost | physical harm and legal exposure | shame, exposure, abandonment of care | wrong conclusion, lost work | wrong purchase, lost sale, hidden cost | lost time, lost trust in the tool | broken immersion, lost progress, wrong spend |
| Expertise and frequency | expert, continuous, mandatory | novice, intermittent, private | expert, daily, primary work surface | novice in this product, often a single visit | expert, inside a working loop | mixed, voluntary, long tail of hours |
| Attention conditions | interrupted, time-pressured, shared devices | private, sometimes distressed, shared household devices | sustained sessions, high information volume | divided attention, mobile, transient | focused and self-directed | immersed, time-pressured during play |

Answer the questions in the stated order; the worst credible harm and its reversibility lead, and a tie at one question falls through to the next. Two columns that stay tied resolve to the one with the higher error cost.

### Blend rule

A product that spans domains gets one primary playbook and one secondary.

- The primary is the playbook where the worst credible harm lands. Walk it in full, marking each rule applicable or not applicable with a reason.
- From the secondary, take only the patterns that do not weaken a primary rule.
- Where a secondary pattern conflicts with a primary rule, the primary rule wins and the conflict is recorded.
- Different surfaces may run different primaries under one System spec. A clinician-facing surface with a patient-facing surface runs the clinical playbook on the first and the trust-sensitive playbook on the second, sharing tokens but not sharing density, alerting, or confirmation rules.
- Record the blend in the Design Brief next to B3.

### Deviation record

Every departure from a playbook rule is written into the deliverable in this shape:

```
Deviation: <playbook> / <rule>
Reason: <B-ID trace and the product fact that overrides the rule>
Mitigation: <what replaces the protection the rule provided>
```

A deviation with no mitigation is a defect, not a decision.

When no playbook fits, build a custom risk profile from the same ordered questions, take the nearest column's rules as candidates marked applicable or not applicable, and record the mismatch in B11 with the decisions it puts at risk.

### Numeric values

Values below are tagged. A constant is an established public standard, cited by criterion or metric name. A working default is a starting value the designer tunes against the product and its evidence. No value here is a research finding, and none is presented as one.

### Review-only engagements

A review with no design deliverable still loads the matched playbook. The cautions, the refuse list, and the accessibility floor become the criteria for the Critique report at Step 7.

## Playbook 1. Clinical and safety-critical

The flagship profile. Read this playbook when the product touches patient care, emergency response, industrial control, transport, or any surface where an interface error reaches a body.

### Users and stakes

Clinicians, technicians, and operators working under interruption, time pressure, and personal accountability. Devices are shared, mounted, or worn; hands are gloved or occupied; ambient light ranges from a dim ward at night to direct sun. Use is mandatory rather than chosen, so the product cannot buy tolerance with delight. Secondary readers include patients, families, auditors, and safety officers, each reading the same record for a different purpose.

### Error cost profile

Asymmetric and frequently irreversible. Separate the classes before designing any confirmation:

- Errors of commission that reach the physical world: wrong subject, wrong side, wrong dose, wrong energy. No undo exists. Only pre-action verification protects against these.
- Errors of omission: a missed alarm, an unread value, an unfinished task after an interruption. Persistence, glanceability, and alert design protect against these.
- Record errors: a wrong entry in a document. Reversible. Undo protects against these better than a confirmation dialog does.

Design friction against the first class, memory against the second, and reversal against the third. Applying one remedy to all three produces both alarm fatigue and dangerous speed.

### Signature patterns that fit

- Interruption-tolerant work. Persist partial task state per user and per subject; on return, restore the field last touched and mark what was entered and what remains. Drafts survive session end and screen lock. No modal blocks the whole application while a task is parked. Show elapsed time on resumption when the gap exceeds 5 minutes (working default).
- Subject identity band. Any surface that acts on a specific subject keeps the identifier, and one distinguishing attribute, fixed and visible. An interrupted user must not be able to act on the wrong record after returning.
- Glanceability, meaning the primary value is readable at working distance, at an angle, and in one look. Working defaults: primary value 32 to 48 px on a bedside or wall display, label 14 to 16 px, value-to-label size ratio at least 2 to 1, tabular numerals, decimal alignment, identifiers chunked in groups of 3 to 4 characters. Raise text contrast toward the 7:1 ratio of WCAG 2.2 criterion 1.4.6 at AAA level for primary values, because angle and ambient light erode effective contrast (constant for the ratio, working default for where it applies).
- Color reserved for state. Saturated hue carries clinical state only: alarm, warning, out of range, pending verification, verified. Chrome, navigation, and decoration stay neutral. Working default budget: at most three meaning-bearing hues in one view. Every state color is paired with text, shape, icon, or position, per criterion 1.4.1 Use of Color (constant).
- Graded alerts. Three levels at most (working default), each with a distinct visual form and, when audible, a distinct sound. One condition produces one alert regardless of how many views display it. Acknowledgement survives navigation. Every proposed alert is charged against the existing alert budget, and any alert whose acknowledgement rate approaches total with no state change is being cleared reflexively and must be removed or regraded (practitioner claim). Announcement to assistive technology follows the same grading: only the top tier interrupts immediately, and lower tiers accumulate into a periodic batched summary, because constant announcement drives users to silence the screen reader. Design the no-acknowledgement path: an alert unacknowledged past its tier's interval escalates to a named fallback recipient or channel rather than repeating louder.
- Asymmetric confirmation friction. Routine, reversible, high-frequency actions carry zero friction plus undo. Irreversible or destructive actions carry confirmation that names the specific object and the consequence in the same sentence, and re-authentication or a second person where the risk warrants it. A confirmation prompt that names no object trains dismissal and protects nothing.
- Undo over confirmation where reversible. Default to acting immediately with a persistent reversal path: a toast for 10 seconds (working default) plus a permanent activity entry that supports reversal for the duration of the encounter. Where the action leaves the software and reaches the world, replace undo with pre-action verification such as an identifier scan or an independent second check.
- Density with legibility. Dense layouts are correct here, because scrolling costs time and hides context. Hold a legibility floor while raising density. Working defaults: body text no smaller than 14 px, 16 px beyond 60 cm viewing distance; line height at least 1.4; at least 8 px of clear space between adjacent targets; no truncation of names, identifiers, or units.
- Read-back before commit. Show what the system will record, in the units the user typed, before the record is written. Always display units; never let a locale default decide a clinical unit.
- Time discipline. Absolute timestamps with an explicit date once an event falls outside the current shift, relative time only inside it, and a time zone wherever the system spans sites.
- Work queues, not feeds. A countable, sortable, filterable list with a stable position and a visible total. Position survives navigation and refresh.

### Cautions and failure modes

- Alarm fatigue produced by ungraded alerts. Volume, not salience, is the failure. Adding contrast to an ignored alert makes the next one worse.
- Modal dialogs that block a parked task, and auto-logout that discards unsaved work. Separate session security from work preservation: lock the screen, keep the draft.
- Motion that delays legibility. A state change reaches its final readable form within 100 ms (working default); decorative transitions are removed rather than shortened.
- Hover-only affordances on gloved or touch surfaces, and icon-only controls for consequential actions.
- Low-contrast grey for secondary data. In this domain the secondary data is still clinical data.
- Dark themes chosen for style rather than for the room. Choose per ambient environment and verify contrast in both themes. Where the brief states an environment-variability fact such as variable lighting, glare, or night use, the System spec either derives the second theme with verified pairings or records the deferral as an accepted finding with an owner and a reason; deferral by silence is a critique finding.
- Truncated names and identifiers, the direct route to acting on the wrong subject.
- Infinite scroll or auto-refreshing lists that move rows under the pointer. Buffer live updates behind an explicit control, with one exception: an arrival in the top alert tier bypasses the buffer and inserts immediately, marked as new, because a critical subject waiting behind an update control is a worse failure than a moving row.
- Degraded operations left to the framework. Networks fail and fallback procedures are real: name the offline or downtime state and the procedure in force, give the record a print surface where paper procedures depend on it, and resolve write conflicts by showing both versions with authorship rather than merging silently.
- A design validated only on a quiet desk. Review it interrupted, gloved, at distance, and at night.

### Refuse list

- Gamification of clinical action: points, badges, streaks, leaderboards, or celebratory motion attached to documentation, adherence, throughput, or any care action.
- Engagement mechanics: notifications scheduled to raise return rate rather than to report a state change.
- Fabricated urgency: countdowns or pressure copy not tied to a real clinical deadline.
- Decorative use of alarm color anywhere outside state.
- Deceptive consent: pre-checked boxes, hidden opt-out, or consent bundled with an unrelated action.
- Advertising, upsell, or cross-sell inside a care workflow.
- Aesthetic minimalism that strips labels from consequential controls.
- Silent experiments on a safety-relevant control without a named review by the product owner.
- Any alarm behavior change shipped without the validation the product's regulatory position requires.

### The template tell for this domain

A clinical product rendered as a consumer dashboard: a greeting card at the top, three rounded stat tiles with pastel gradients, an illustrated empty state, a bar chart with no units and no time grain, a five-tab icon-only bar at the bottom, one accent hue applied decoratively across the whole surface, 24 px radii, and generous whitespace that pushes the work below the fold. It reads as friendly and cannot be used at speed.

Escape: rebuild from the work. Start at the highest-frequency task and its interruption pattern. Give the primary value the largest type on the screen. Order the layout by the sequence of the physical workflow. Let neutral chrome recede so hue can mean something. Replace the greeting with the subject identity band, and replace the illustrated empty state with a statement of what is expected and by when.

### Accessibility and compliance floor

- WCAG 2.2 AA throughout (constant): 4.5:1 body text and 3:1 for large text and interface components, criteria 1.4.3 and 1.4.11. Raise primary values toward 7:1, criterion 1.4.6 at AAA level.
- Criterion 1.4.1 Use of Color: no state carried by hue alone. Verify in grayscale and under protanopia and deuteranopia simulation.
- Criterion 2.5.8 Target Size at AA level sets a 24 by 24 CSS pixel floor (constant). Use 44 by 44 or larger for gloved use, moving vehicles, or wall-mounted displays (working default).
- Criterion 2.2.1 Timing Adjustable: every timeout is extendable, and work in progress survives it.
- Criterion 2.3.1: no more than three flashes in any one second. Flashing is never the alarm mechanism; use sustained state plus sound.
- Criteria 1.4.4 and 1.4.10: text resizes to 200 percent and content reflows at 320 CSS pixels, since staff raise zoom on shared displays. Two-dimensional data may scroll in both directions; the controls around it may not.
- Criterion 2.1.1 Keyboard: full keyboard operation. Many stations are driven by keyboard, scanner, or pedal rather than a pointer.
- Criterion 3.3.4 Error Prevention for data modification and deletion: reversible, checked, or confirmed.
- Confirm the governing regime with the product owner and record it in B5. Where the software or its host device is regulated, changes to alarm behavior, dosing, or diagnostic display may require formal review and validation before release. Do not assume the regime from the field alone.

## Playbook 2. Trust-sensitive personal

Therapy and mental health, physical wellbeing, personal finance, legal exposure, and any product that holds what a person would not say out loud.

### Users and stakes

Individuals disclosing sensitive information, often alone, sometimes in distress, frequently on a device another household member can open. Expertise in the subject is low and emotional load is high. The relationship is voluntary and fragile: a person who feels judged, exposed, or sold to leaves quietly and does not return.

### Error cost profile

The expensive errors are disclosure errors and interpretation errors, not input errors.

- Disclosure: a notification legible on a lock screen, an entry visible to a household member, a share sent to the wrong recipient. No undo reverses these.
- Interpretation: a summary that reads as a diagnosis, a projection that reads as a promise, a score that reads as a verdict.
- Financial errors carry a money cost and a trust cost. The trust cost is larger and repairs more slowly.

### Signature patterns that fit

- Progressive disclosure of intimacy. Ask the least sensitive item first, state the reason for each sensitive field at the point of asking, and make optional fields visibly optional.
- A local control surface. One obvious control for what is stored, what is shared, and what is deleted, reachable from the surface where the data was entered rather than from a settings tree.
- Discreet mode. Notifications that carry the product name and a neutral prompt with no content (working default), amounts and titles hidden behind a deliberate reveal, and a fast screen blank.
- Reversible commitment. A person edits or deletes an entry without giving a reason and without a retention message that reads as pressure.
- Non-judgmental state language. Report state without evaluation: three of the last seven days recorded, rather than a broken streak. Absence is shown as absence.
- Calm defaults. No sound on open, motion under 200 ms with a reduced-motion variant (working default), no celebratory motion attached to a sensitive event.
- Separation of the person's words from the system's interpretation. A persistent visual and textual distinction, never a blended summary that reassigns authorship.
- A visible exit and a route to human help on every surface that can surface distress. Where risk language appears, route rather than resolve.
- Session honesty. Make it plain when something is recorded, when it is transcribed, and when a person will read it.
- Money specifics. Show the amount a person can act on, distinguish posted from pending, present projections with a stated basis and a visible range, and never give a projected figure the typographic role of an actual balance.
- Empty state as invitation. State what the space is for and offer one small entry. Do not scold.

### Cautions and failure modes

- Streaks and loss framing convert a lapse into shame and produce quiet abandonment. Where a continuity signal is required, use a cumulative count that never resets (working default).
- Cheerful copy on a bad day reads as dismissal. Write in a register that stays adequate at the worst state the product can display.
- Personas that claim feeling, memory, or clinical authority the product does not have.
- Progress rings that imply a target the person never set.
- Comparison against other users. Social proof harms here.
- Notification volume as a growth tactic. Each notification maps to a state change the person asked to hear about.
- Illustration that infantilizes adults handling adult problems.
- Composite scores, such as a wellbeing score or a financial health score, that compress a situation into one number with no stated method and no route to the inputs.
- Soft palettes that fail contrast. Softness is a hue and saturation decision, never a contrast decision.

### Refuse list

- Guilt copy and confirmshaming, meaning a decline option worded to insult the person choosing it.
- Fabricated urgency: countdowns, expiring offers, or prompts claiming someone is waiting.
- Streak-loss anxiety mechanics, including dramatized loss and paid streak repair.
- Manufactured social pressure: invented peer counts or prompts styled as spontaneous testimony.
- Cancellation asymmetry: a cancel route longer than the signup route, a mandatory reason, retention interstitials, or cancellation moved off the surface where the subscription began.
- Advertising or targeting built from sensitive categories inferred from a person's entries.
- Clinical or financial claims the product cannot support: no diagnosis, no prognosis, no treatment instruction, no expected return presented as fact.
- Pre-checked consent for sharing, training, or marketing.
- Emotional-state detection displayed as a verdict without the person's confirmation.

### The template tell for this domain

A pastel gradient background, rounded cards stacked to the bottom of the screen, an illustrated character with a speech bubble, one large motivational sentence, a flame streak counter, a row of five mood faces, and a bottom sheet requesting the first entry. The words are warm, the design commits to nothing, and the same screen would serve meditation, budgeting, or journaling without a single change.

Escape: design for the worst moment the product must hold, then check that the good moments still work. Choose type and color that stay dignified when the number is bad. Replace the mood faces with the vocabulary the person actually uses, collected at Topic 6. Replace the streak with a record of what was said or spent. Give the privacy control a visible place on the surface it governs.

### Accessibility and compliance floor

- WCAG 2.2 AA (constant). Pastel text on white fails criterion 1.4.3 routinely; verify every pair, including disabled and hint text.
- Criterion 1.4.11 Non-text Contrast at 3:1 for state indicators and control boundaries, the most common failure in soft palettes.
- Criterion 2.2.2 Pause, Stop, Hide for breathing animations and any moving guidance.
- Criterion 3.3.8 Accessible Authentication at AA level: no cognitive test to sign in, and paste allowed in credential fields.
- Criterion 2.2.1 Timing Adjustable for any guided exercise on a timer.
- Write at a reading level that holds under stress: short sentences, concrete words, no clinical jargon without a plain restatement (tested practice).
- One primary action per screen in any flow a distressed person may enter (working default).
- Assume a shared device. Design the lock screen, the recents preview, and the notification surface as part of the product.
- Confirm the data protection and financial conduct regime with the product owner and record it in B5. Sensitive-category data, cross-border transfer, minors, and advice each carry obligations that differ by market. Design to the strictest applicable reading and never write a claim the compliance position cannot support.

## Playbook 3. Data-dense enterprise and analytics

Administrative consoles, operations tools, analytics surfaces, and any product where a professional reads volume and acts on records.

### Users and stakes

Analysts, operators, and administrators whose primary work surface this is, for hours per day, for years. Expertise starts high and grows. The buyer is often not the user, which pulls requirements toward demonstration appeal and away from daily throughput. Say who the surface serves in B2, then design for that person.

### Error cost profile

Mostly recoverable and expensive in time. The dominant costs, in order:

- Misreading: a wrong conclusion drawn from an unlabeled aggregate, a truncated axis, or a rate with no denominator. This cost propagates into decisions made elsewhere and is the one to design against hardest.
- Lost work: a filter set, sort order, and scroll position rebuilt after every navigation.
- Bulk action on the wrong selection, where the blast radius is the whole selection.

### Signature patterns that fit

- Density as a setting. Ship comfortable and compact row heights (working defaults: 48 px and 32 px), design both, and persist the choice per user.
- The table as the primary object. Sortable columns, per-column filters, pinned headers and key columns, resize and reorder with persistence, tabular numerals, decimal alignment, and units in the header rather than repeated in every cell.
- State in the address. Filters, sort, page, and selected record encoded in the URL so a view is shareable, bookmarkable, and restorable. High-value and commonly missing (practitioner claim).
- Saved views as first-class objects: named, shared, owned, dated. The default view is a saved view like any other.
- Selection safety. Show the exact count and the criterion at the point of action, for example applying to 1,284 rows matching the current filter. Distinguish everything on this page from everything matching. Require typed confirmation above a threshold or for any irreversible action (working default threshold: 100 rows), and act plus undo below it.
- Keyboard completeness. A command palette, row navigation, and shortcut parity for every high-frequency action, with the shortcut shown in the menu that performs it.
- Disclosure by depth. Summary row, expandable detail, then a full record surface. Keep the user's position when opening detail; prefer a side panel over full-page navigation for comparison work.
- Chart discipline. Label axes with units, start bar value axes at zero, state aggregation and time grain in the subtitle, mark incomplete periods, show sample size for any rate, and give every chart a table view.
- Freshness and cost. Show the data timestamp and, where queries are expensive, the cost. Use skeletons for structure only; never animate a number into place while it is being read.
- Failure per component. Empty, partial, and error states belong to each widget. One failed query must not blank a dashboard.
- Permission-aware rendering. Show a disabled control with the reason when the user could obtain the permission; hide it when its existence is confidential.
- Export as a designed path. Analysts leave for a spreadsheet. Make the exit complete and correct rather than pretending it does not happen.

### Cautions and failure modes

- The decorative dashboard: tiles chosen for visual balance rather than for a decision someone makes. Every tile answers a named question for a named role.
- Card grids replacing tables. Cards destroy scanning, alignment, and comparison.
- Infinite scroll in a work list. Use pagination with a stable total, or virtualized scroll with a position indicator and a jump control.
- Modal detail views, which make comparison impossible.
- Filter state lost on navigation, the most frequent complaint in this domain (practitioner claim).
- Icon-only toolbars in a product used by many roles. Daily users learn icons; occasional administrators never do.
- More than five color-coded status categories. Add shape or text before adding a sixth hue.
- Sparklines and gauges that carry no readable value.
- Live updates that reorder rows under the pointer. Buffer them and offer an update control.
- Demonstration-tuned front pages that cost the daily user a click on every task.

### Refuse list

- Vanity metrics presented as decisions.
- Truncated value axes, dual axes arranged to imply a correlation, and three-dimensional effects on two-dimensional data.
- Aggregates without denominators and rates without sample size.
- Hidden exclusions. Any filter that removes rows from a total is visible in the view that shows the total.
- Engagement mechanics inside a work tool: streaks, badges, or celebratory motion on routine completion.
- Bulk destructive action without an exact count and a reversal path.
- Autoplaying motion in a surface people read for hours.
- Upsell modals interrupting a task inside a paid work surface.

### The template tell for this domain

A rail of icon-only navigation, four tiles across the top each with a percentage and an upward arrow, a line chart with no units, a donut chart, and a five-row table stub with a view-all link. Every number is round, no time grain is stated, no comparison basis is given, and the layout matches every dashboard template in circulation.

Escape: start from the decision, not the canvas. Name the three decisions this role makes on this surface, write the question each one asks, and lay out the answer in the order the decision needs. Put the table first when the work is per record. Replace the tiles with a stated comparison basis and a time grain. Delete any tile whose owner cannot name the action it triggers.

### Accessibility and compliance floor

- WCAG 2.2 AA (constant). Dense interfaces fail criteria 1.4.11 and 2.5.8 most often.
- Criterion 2.5.8 Target Size at AA level: hold 24 by 24 CSS pixels even in compact density, using spacing rather than shrinking the hit area.
- Criterion 2.1.1 Keyboard for every table interaction, including sort, filter, selection, and column resize, with a focus indicator that survives dense backgrounds (criteria 2.4.7 and 2.4.11 Focus Not Obscured).
- Every chart carries a non-visual equivalent: an accessible name, a text statement of the finding, and a data table.
- Criterion 1.4.1: series identified by direct label, pattern, or marker, never by hue alone.
- Criteria 1.4.4 and 1.4.10: text resizes to 200 percent and content reflows at 320 CSS pixels. Two-dimensional data may scroll in both directions; surrounding controls and text still reflow.
- Criterion 1.4.12 Text Spacing must survive at compact density.
- Public-sector and large-enterprise procurement commonly requires an accessibility conformance statement (practitioner claim). Produce the evidence while designing rather than after.

## Playbook 4. Consumer commerce and marketing

Storefronts, checkout, subscription signup, landing pages, and any surface that asks a stranger for money or attention.

### Users and stakes

Shoppers and prospects arriving from search, social, or a message, with intent ranging from idle to committed. Expertise in this product is near zero and expertise in the category convention is high. Most arrive on a phone, on an unreliable network, once. Their stakes are money, a wrong purchase, return friction, and privacy. The business stakes are conversion, returns, and reputation.

### Error cost profile

Financially reversible and trust-expensive. The costly errors are the wrong item bought, a total that changes at the last step, an account created by accident, and a subscription that proves hard to leave. Every one of them is a design decision, not a user mistake.

### Signature patterns that fit

- Total cost early. Shipping, tax basis, and fees stated before the final step. A surprise at the last step is a leading abandonment cause (practitioner claim).
- Guest checkout as the default for ordinary one-time purchases. Offer the account after the purchase, with the reason stated. Requiring identity is legitimate where fulfillment, entitlement, regulation, or the product itself requires it, and the requirement is stated at the point it binds.
- Product evidence. Photography at real scale, dimensions and materials in text, fit and size guidance, and the return policy reachable without leaving the page.
- Review integrity. Show the distribution and the count, allow sorting by recency and rating, mark verified purchases, and leave negative reviews reachable.
- Stock and delivery truth. Real availability and a real delivery range. Invented scarcity is refused below.
- Form discipline. One column, correct input types, autocomplete tokens, validation on blur rather than on keystroke, no blocked paste, and errors written next to the field in plain words.
- Address and payment reality. Support autofill and password managers, offer lookup for addresses, and keep the cart across sessions and devices.
- Persistent, editable cart at every step of checkout.
- Performance as a design decision. Reserve layout space to prevent shift, size and compress images for the worst supported network, and give the offer to the largest content element. Published thresholds (constants): Largest Contentful Paint at or under 2.5 seconds, Cumulative Layout Shift at or under 0.1, Interaction to Next Paint at or under 200 milliseconds, each assessed at the 75th percentile.
- Landing structure from the offer. The question the visitor arrives with, answered in the first screenful in the visitor's words; proof next; objections in the order they occur; one action repeated at each decision point.
- Consent asked at a moment of value, stating what will be sent and how often, with decline equal in prominence to accept.

### Cautions and failure modes

- Rotating hero carousels. The later slides are rarely seen (practitioner claim), and rotation conflicts with criterion 2.2.2.
- Arrival interstitials, especially on small screens.
- Sticky bars and chat widgets that together consume more than 15 percent of a small viewport (working default).
- Personalization with no signal behind it.
- Breaking category convention for novelty. Shoppers use convention to find price, size, and cart.
- Copy that describes the product to the company rather than to the buyer.
- Discount codes and free-shipping thresholds revealed only at the end.
- Video that plays with sound.
- Trust badges with nothing behind them.

### Refuse list

- Fabricated urgency and scarcity: resetting countdowns, invented stock counts, invented viewer counts.
- Confirmshaming decline links.
- Drip pricing, meaning fees disclosed only at the final step.
- Pre-checked add-ons, insurance, subscriptions, or marketing consent.
- Cancellation asymmetry: signup in one click, cancellation by phone or by a hidden route.
- Disguised advertising, and decline controls styled to be missed.
- Misdirection: giving the option that favors the business the only visible affordance, or styling the neutral option as unavailable.
- Reference prices never charged.
- Forced account creation for an ordinary one-time purchase that fulfillment, entitlement, regulation, or the product does not require.
- Consent interfaces where accepting takes one click and declining takes several.

### The template tell for this domain

A full-width hero with a stock photograph and a centered sentence, three feature cards with line icons, a logo strip, one testimonial with a round avatar, a three-tier pricing table with the middle tier badged, an accordion of questions, and a closing action band on a gradient. The copy would sell any product in any category.

Escape: write the offer in one sentence in the buyer's vocabulary, then design around the evidence needed to believe it. Replace the stock photograph with the product doing its job. Replace the feature cards with the buyer's objections in the order they arise. Cut any section that moves no specific doubt.

### Accessibility and compliance floor

- WCAG 2.2 AA (constant). Criterion 1.4.3 fails most often on text over imagery; place text on a solid or scrim layer and verify the ratio at the smallest breakpoint.
- Criterion 2.5.8 Target Size at AA level: 24 by 24 CSS pixels minimum. Platform guidance sets higher practical minimums of 44 by 44 points and 48 by 48 density-independent pixels; use those for primary commerce actions (constants).
- Criterion 2.5.7 Dragging Movements: any slider, carousel, or drag interaction needs a single-pointer alternative.
- Criteria 3.3.7 Redundant Entry and 3.3.8 Accessible Authentication in checkout: do not request the same data twice in one process, allow paste, and support password managers.
- Criterion 1.3.5 Identify Input Purpose: autocomplete tokens on every checkout field.
- Criterion 3.3.4 Error Prevention for financial commitments: reversible, checked, or confirmed before the charge.
- Criterion 2.2.2 for carousels, countdowns, and animated banners.
- Honor reduced-motion preferences for parallax and scroll-driven effects; vestibular triggers concentrate in this domain.
- Consent presentation is legally constrained in several markets, and the constraints differ. Confirm the markets in B5 and design to the strictest.

## Playbook 5. Developer and professional tools

Command-line tools, editors, consoles, software development kits, and the professional instruments of any craft where the user builds things.

### Users and stakes

Engineers, operators, designers, and other professionals whose tool sits inside a working loop they repeat hundreds of times a day. Expertise is high and self-directed: users read documentation, write configuration, and automate around the product. Adoption is bottom-up and reputation-driven, and the audience evaluates tools for a living.

### Error cost profile

Usually recoverable, and the recovery path is itself the product. The expensive failures are an error message that does not name the cause, a destructive command with no dry run, a silent state change, and a slow inner loop. Trust here is lost to surprise rather than to plainness.

### Signature patterns that fit

- Speed as the primary design value. Measure the loop from action to feedback and design against that number. Working defaults: inner-loop actions respond under 100 ms; anything past 1 second shows progress, states what it is doing, and stays cancelable.
- Keyboard completeness and a command palette. Every action addressable by name, with shortcuts discoverable in place.
- Text as interface. Output that is selectable, copyable, and searchable. Identifiers copy in one action. No consequential value rendered only as an image or a canvas.
- Errors that teach. Name what failed, the input that caused it, the expected form, and the next command or control. Include a searchable error identifier and link to the specific documentation anchor rather than to the documentation root.
- Dry run and preview for anything destructive, showing the exact set of changes before applying them.
- Configuration parity. Anything settable in the interface is settable in a file or through an API, and the interface can show the file equivalent of the current state.
- Context always visible. Environment, account, target, and version shown on every consequential surface, with production visually distinct and typed confirmation required there (working default).
- Progressive complexity. A default path that works with no configuration, plus a visible route to every escape hatch. Advanced controls are placed, not hidden.
- Monospace discipline. Code and identifiers in a monospaced family no smaller than 13 px (working default), with a distinguishable zero, and every syntax token class meeting 4.5:1 against its background in every shipped theme.
- Documentation inside the product: runnable examples, a copy control on every snippet, and content versioned to the installed version.
- Empty states that give a working command rather than an illustration.
- History and audit. Every automated action inspectable afterward, with a timestamp and an actor.

### Cautions and failure modes

- Marketing register inside the tool. This audience discounts enthusiasm and reads for mechanism.
- Onboarding tours that block the first real task. Put guidance where the work happens.
- Hiding the mechanism. A tool that cannot be reasoned about cannot be trusted with production.
- Icon-only interfaces, which defeat search, documentation, and support.
- Animation in a surface used all day.
- Differentiating by theme while the loop stays slow.
- Modal dialogs interrupting a long-running operation.
- Breaking the keyboard conventions of the surrounding environment.
- New names for established concepts. Renaming a familiar thing taxes every user forever.

### Refuse list

- Telemetry without disclosure and a real opt-out.
- Destructive defaults, including an irreversible action as the default control in a dialog.
- Documentation behind a sign-in wall.
- Performance comparisons without a stated method, and benchmark figures the product cannot reproduce.
- Engagement notifications from a tool that should stay silent.
- Output formats designed to prevent exit.
- Automatic updates that change behavior with no changelog entry and no way to pin a version.
- Upsell interstitials inside a paid tool.

### The template tell for this domain

A dark surface with a violet-to-blue gradient, a terminal window in the hero showing three lines of invented output, three feature cards with line icons, a logo strip under a trust sentence, and a documentation site with a large sidebar and no runnable examples. Nothing on the page could only be this product.

Escape: show the real loop. Put a real command and its real output in the first screenful and let the output carry the visual weight. Design the error state before the success state. Replace the feature card row with the three problems the tool removes, stated in the user's terms.

### Accessibility and compliance floor

- WCAG 2.2 AA (constant), including every shipped syntax theme. Comment and secondary token colors fail criterion 1.4.3 most often; verify each token class in each theme.
- Criteria 2.4.7 and 2.4.11: focus visible and not obscured, verified on dark surfaces where low-contrast focus rings disappear.
- Criteria 2.1.1 and 2.1.2: full keyboard operation with no keyboard trap in an embedded editor, and a documented way to move focus out of one.
- Criterion 1.4.12 Text Spacing survives in dense layouts and in code views.
- Criterion 1.4.5: no interface text delivered as an image.
- Live regions announce the completion of a long-running operation once, rather than on every progress tick.
- Terminal color pairs meet contrast in both the light and the dark theme, or the theme does not ship.

## Playbook 6. Games and entertainment

Games on any platform, plus interactive entertainment where the experience itself is the product.

### Users and stakes

Players who chose to be here and can leave at any moment. Expertise spans a first session to a thousand hours. Input and distance vary widely: a controller at roughly 3 m, a phone in one hand, a keyboard at desk distance, or a headset. The stakes are low in consequence and high in commitment. A confusing interface breaks immersion, lost progress ends the relationship, and an accidental purchase ends it with anger.

### Error cost profile

Split the two categories explicitly and never treat them alike.

- In-fiction failure is the product. Dying, losing, and mistiming are the experience and must not be softened by the interface.
- Interface failure is a defect: a misread cooldown, an unreadable subtitle, an unskippable sequence, a mistaken purchase, lost progress. Friction, confirmation, and undo belong here and only here.

The two errors that end the relationship are lost progress and accidental spending.

### Signature patterns that fit

- The two-layer model. The diegetic layer, meaning elements that exist inside the fiction, carries style. The operational layer, meaning menus, settings, accessibility options, store, and error states, carries readability and follows standard interface rules with the game's palette and type applied inside contrast limits.
- A stated resolution rule for style against readability: style yields for anything the player must read in order to act, and holds for anything the player reads for pleasure. Write the rule into the System spec so it is not renegotiated on every screen.
- Readability floor by distance. Working defaults: 28 px at 1080p for a 3 m viewing distance, 16 px minimum on a handheld at 30 cm, body text out of decorative display families, and any text over moving art placed on a scrim that holds 4.5:1.
- Redundant encoding for action-critical state. Health, cooldown, ammunition, and timers use position, size, and shape alongside color. Peripheral vision resolves position and motion better than hue (tested practice).
- Teaching by playing. One mechanic at a time in the first playable moment, every tutorial skippable, and every skipped item re-openable from a reference surface.
- Input parity. Full remapping on every device, hold-versus-toggle for every hold action, and an alternative to any required simultaneous input.
- Assist separated from difficulty. Accessibility assists stay out of the difficulty setting so a player never trades challenge for access.
- Interruption-safe saving. Save often, show what was saved and when, and make quitting safe at any moment. On handheld platforms, assume interruption mid-action.
- Honest store surfaces. Real currency shown beside any virtual currency, a confirmation naming the item and the real price, no purchase control adjacent to a frequently pressed action, and a purchase history reachable inside the product.
- Settings before play. Subtitles, contrast, motion, and input options reachable before the first scene and from any pause state, grouped and previewed live.
- Feel budget. Input to visible response under 100 ms for direct control (working default), lower for aiming and rhythm.

### Cautions and failure modes

- Style leaking into the operational layer: ornamental type in a settings menu, decorative frames crowding text, textures under body copy.
- Diegetic-only feedback for a state the player cannot afford to miss.
- Color as the only carrier of team, faction, threat, or rarity.
- Motion-heavy art behind menu text.
- Unskippable logos, cutscenes, and repeated animations.
- Type sized to the art rather than to a scale. Test at the smallest supported display and the longest viewing distance.
- Layouts sized to the shortest language. Allow 30 to 40 percent text expansion (working default) and design for vertical and right-to-left scripts.
- A wall of tutorial text in the first minute.
- Blurred boundaries between free and paid content.

### Refuse list

- Predatory monetization: purchase controls placed where a mis-tap is likely, currency layers that obscure real cost, offers timed against a loss, and pressure aimed at children.
- Randomized reward mechanics with undisclosed odds where disclosure is expected or required. Confirm the market rules and record them in B5.
- Fabricated player counts or invented multiplayer pressure.
- Progress destruction used as a monetization lever.
- Advertising that cannot be dismissed after its stated duration, or a close control styled to be missed.
- Accessibility options placed behind a paywall or an unlock.
- Deceptive age gates and bundled consent.

### The template tell for this domain

A neon-glow interface over a blurred screenshot, one angular frame set applied to every panel regardless of content, a wide-tracked uppercase display family used for body text, and a settings menu that inherits all of it. The result reads as a genre skin laid over a generic template rather than a system built from this game's information needs.

Escape: list the states a player must read while acting, and design those first at the real viewing distance with the real art behind them. Let style live in the frame, the sound, the transitions, and the moments between action. Build the operational layer in the plainest form that still carries the palette, and prove it readable before adding ornament.

### Accessibility and compliance floor

- WCAG 2.2 AA applies directly to menus, settings, store, and any text surface (constant). Hold the same contrast targets for in-play text as a design floor even where no standard compels it.
- Criterion 2.3.1: no more than three flashes in any one second. Provide a photosensitivity notice and an option to reduce flashing and screen shake.
- Subtitles offered at first launch, with adjustable size, background opacity, and speaker labels. Working defaults: 28 px at 1080p on a background at 60 percent opacity.
- Full input remapping, and a single-pointer alternative to any drag on touch, per criterion 2.5.7.
- Color vision support beyond a screen filter: change shape and pattern rather than hue alone. Verify under protanopia, deuteranopia, and tritanopia simulation.
- Motion controls exposed to the player: field of view, camera shake, motion blur, and head movement.
- Separate volume controls for music, effects, and voice, plus a visual equivalent for every action-critical audio cue.
- Platform certification includes interface requirements and can block release. Confirm the current requirement list with the product owner and record it in B5.
