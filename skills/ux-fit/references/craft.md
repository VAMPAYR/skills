# Craft

The derivation method: how a Design Brief becomes concrete token values. Load this file at Step 4, after references/foundations.md. Foundations state what the medium and the human body allow. This file states how to turn brief facts into the specific numbers, families, and curves that go into the System spec.

**Trace rule.** Every value produced here cites at least one B-ID. A value with no citation is a default, and a default ships only when it is named as a default with the reason it is safe for this product.

## Derivation order

Work in this order. Each step consumes the output of the ones before it.

1. Type, from B6 register and B2 users.
2. Color, from B5 brand facts or B3 domain semantics, verified against the contrast constants.
3. Spacing and density, from B2 expertise and B1 content volume.
4. Layout, from the shape of the content in B1.
5. Radii and elevation, from B6 register and the display context in B2.
6. Motion, from B6 register and B3 cost of error.
7. Microcopy voice, from B6 register and B3 domain terminology.

Type comes first because it fixes the vertical rhythm that spacing must match. Color comes before layout because a failed contrast check can force a role reassignment that changes what the layout can carry.

---

## 1. Type selection

### 1.1 Register adjectives to typeface class

Read the three target adjectives and the three anti-adjectives in B6. Map them to a class, never to a named family. The class is the decision; the specific family is a later selection inside the class. Close the loop at engagement time: derive the class and its selection criteria from B5 and B6, then select concrete candidate families against the client's actual constraints, licensing, licensed weights, script coverage, and loading budget, and publish a fallback stack beside the chosen family. This file stays family-agnostic; the engagement output names families.

| Register in B6 | Class to select | Traits that produce the reading |
| --- | --- | --- |
| Exact, clinical, neutral, institutional | Neo-grotesque or humanist sans | Even stroke weight, large x-height, closed forms, tabular figures available, disambiguated 0, 1, l, I |
| Warm, human, approachable | Humanist sans, or old-style serif | Open apertures, calligraphic stroke variation, generous counters |
| Authoritative, editorial, considered | Transitional or old-style serif for headings, neutral sans for interface | Bracketed serifs, moderate stroke contrast, established reading conventions |
| Technical, engineered, precise | Grotesque sans with a monospace for data | Mechanical terminals, a real monospace rather than a letter-spaced sans |
| Loud, urgent, promotional | Condensed grotesque or a display face, headings only | Tight sidebearings, heavy weights, high impact per unit of width |
| Ominous, crafted, historic | High-contrast serif or blackletter-adjacent, display only | Sharp serifs, extreme thick-thin, forms that fail at body size |

Rules that hold across all rows:

- Display and decorative classes never carry body text. Assign them to a display role with a size floor stated in the System spec.
- Anti-adjectives in B6 remove classes. A brief that says "never corporate" removes the neo-grotesque row from the display role even when it stays correct for the interface role.
- When B5 names an existing brand family, that family is a constraint, not a decision. Assign it to the role it can carry, and derive the second family around it.

### 1.2 Pairing logic

- Pair across classes, not within them. Two families from the same class read as an error rather than as a pairing.
- One family carries display and headings; the other carries interface and body. Body text uses exactly one family.
- A third family is justified only when data requires a monospace, in which case it is a functional selection rather than a stylistic one.
- Two families is the working ceiling. A single family used across the full weight and width range is a legitimate answer and is often the stronger one when B6 asks for restraint.

### 1.3 Scale ratio from hierarchy depth

Count the distinct levels the content in B1 requires, then choose the ratio so the top of the scale stays usable.

| Levels needed | Ratio range | Reason |
| --- | --- | --- |
| 2 to 3 | 1.414 to 1.618 | Few levels tolerate large jumps; the top stays within a sane display size |
| 4 to 5 | 1.25 to 1.333 | Balanced separation across a mid-depth hierarchy |
| 6 or more | 1.125 to 1.2 | A large ratio at depth produces an absurd top; carry the difference in weight and color instead |

Compute each step as `size(n) = base * ratio^n`, then round to a whole pixel or a half pixel and record the rounded value as the token. Never publish an unrounded computed value; the rounding is part of the decision.

### 1.4 Role assignment

Assign every role a size, weight, line height, tracking, and maximum measure. Minimum role set: display, h1, h2, h3, body, body-strong, caption, overline, and, when the product carries numbers, a data role with tabular figures. Products with code or identifiers add a code role.

---

## 2. Color derivation

### 2.1 Seed

- With brand facts in B5: start from the given values. Treat brand hex values as fixed inputs and derive around them.
- Without brand facts: derive the seed from domain semantics in B3. A domain carries color conventions its users already read, and violating them costs comprehension. Record the convention and the reason before departing from it.
- Never start from a current fashion. A palette that cannot name its origin in B5 or B3 is the purple-gradient tell in core/workflow.md.

### 2.2 Neutrals

Build the neutral ramp before the accent. Nine to twelve steps from the page background to the darkest text, spaced by lightness so that adjacent steps are distinguishable and the ends reach the contrast the text roles need.

Give the neutrals a slight cast borrowed from the seed hue, roughly 2 to 6 percent saturation, so the surface set reads as part of one system. Hold the neutrals free of any cast when the product displays user color as content: medical imaging, photography, print proofing, and color selection tools. That exception traces to B1 and B3.

### 2.3 Functional roles

Assign roles, not colors. The minimum set:

`background`, `surface`, `surface-raised`, `border-subtle`, `border-strong`, `text-primary`, `text-secondary`, `text-disabled`, `action`, `action-hover`, `action-pressed`, `on-action`, `destructive`, `warning`, `success`, `info`, `focus-outer`, `focus-inner`.

Two roles are commonly missed. `border-strong` is the border that identifies a control and must clear 3:1; `border-subtle` is decorative separation that may sit below 3:1 and must never be the sole indicator of a control. Keeping them separate prevents a whole class of contrast failures.

### 2.4 State colors

Derive hover and pressed by moving lightness along the ramp, holding hue and saturation. A state change that shifts hue reads as a different control rather than as the same control in a new state.

Verify the label contrast at each state separately; checking the rest state alone is the common failure. On dark grounds this check frequently fails: a saturated fill cannot gain lightness for hover while holding 4.5:1 for its label. When it fails, carry the state in a second channel, such as a border or an inner highlight, or invert the fill and label roles.

### 2.5 Focus

Give focus a dedicated role that is never reused for anything else. Specify a two-tone ring: an inner stroke that separates from the component fill and an outer stroke that separates from the page. A middle-lightness color can clear 3:1 against both a light ground and a dark one, so a single-color ring is achievable on some palettes; the two-tone form stays the robust default because it holds on variable and unknown grounds. Either way, measure the ring against every adjacent color it can touch before deciding.

### 2.6 Dark variant

A dark theme is a second derivation, never an inversion. Derive one when B2 or B5 states an environment-variability fact such as variable lighting, glare, or night use; where that fact exists and the derivation is deferred, record the deferral as an accepted finding with an owner and a reason. Deferral by silence there is a critique finding. Absent such a fact, a single theme needs no deferral record.

- Do not pair pure black with pure white. Use a near-black background and a near-white text so the ratio stays high without the halo that maximum contrast produces on emissive displays.
- Desaturate saturated accents. The same accent that reads as controlled on a light ground vibrates on a dark one.
- Shadows are close to invisible on dark surfaces. Carry elevation with surface lightness steps and a light top edge instead.
- Step body weight down one level. Light text on a dark ground gains apparent weight.
- Re-verify every pairing. Nothing carries over from the light theme.

### 2.7 Verification

Verify before publishing the palette, and record the measured ratio next to each token:

- Every text pairing at 4.5:1, or 3:1 for text at or above 24 pixels, or 18.66 pixels bold, per SC 1.4.3 (AA), measured on every surface the pairing can sit on. A value that passes on the page ground can fail on a raised surface, and checking the page alone is how that failure ships.
- Every control boundary, state indicator, and information-carrying graphic at 3:1 per SC 1.4.11 (AA).
- Every focus ring against both the component and the page.
- Every state, including hover and pressed, never the rest state alone.
- Every semantic color paired with a second channel per SC 1.4.1 (A).
- Where a texture, grain, scrim, or translucent layer composites over text, the flat-token ratio overstates the rendered value. Hold headroom above the floor, keep the layer off surfaces whose text a user must read in order to act, and name a composited-pixel measurement as a verification requirement rather than asserting the flat number.

A failed check changes the design. Record what changed and why; that record is some of the most useful content in a System spec.

---

## 3. Spacing and density

Map B2 expertise and use frequency, plus B1 content volume, to a base unit and a density mode.

| Brief pattern | Base unit | Density | Row height |
| --- | --- | --- | --- |
| Expert users, daily or constant return, high record volume | 4px | Compact | 28 to 36px |
| Mixed audience, regular return, moderate volume | 8px | Comfortable | 40 to 48px |
| Consumer audience, occasional return, low volume, emotional register | 8px | Spacious | 48px and above |

Rules:

- The base unit fixes the scale: `4, 8, 12, 16, 24, 32, 48, 64, 96` from an 8px base with half-steps, or a 4px base for compact work.
- Compact density never shrinks the hit area below the SC 2.5.8 constant of 24 by 24 CSS pixels. Reduce visible row height and keep the padded target.
- When the product offers density modes as a user setting, derive both from the same base unit so components stay interchangeable.

---

## 4. Layout

Derive the grid from the shape of the content in B1, never from a default column count.

| Content shape in B1 | Structure | Reading pattern |
| --- | --- | --- |
| A list of like records | Table or list with a fixed leading rail; column widths from real data lengths | Scan down one leading column, then across the row that matters |
| A few long documents | Single column capped at the measure from foundations section 2.2 | Continuous top to bottom |
| Heterogeneous items of unknown count | Column count from the item's own content width, wrapping responsively | Sample, then commit to one item |
| A stepped workflow | Step rail plus a work area; the rail holds position, the area holds one step | Linear, with backward reference |
| A canvas or a document being edited | The canvas is the layout; chrome collapses to its edges | Center-out, driven by the artifact |
| A pitch to a first-time visitor | Sections ordered by the question the visitor asks next | Top to bottom, with early exit at any point |

Cross-cutting rules:

- Forms read top to bottom in a single column. Side-by-side fields are correct only for values users hold as one unit, such as a city and a postal code.
- Comparison reads across. Put compared items in adjacent columns with aligned rows, never in stacked cards.
- Dashboards read by priority zone. Fix the zone order from B1 and B9, and hold it; a dashboard whose layout changes with the data cannot be learned.

---

## 5. Radii

Radius is a register signal. Derive it from B6, then apply the two geometry rules.

| Radius | Reading |
| --- | --- |
| 0px | Engineered, institutional, serious, archival |
| 2 to 4px | Neutral and current; commits to little |
| 8 to 12px | Soft, consumer, approachable |
| Full pill | Playful, action-forward, informal |

Geometry rules:

- Scale radius with element size. A large surface needs a larger radius to read as equally rounded as a small control.
- Nest correctly: `inner radius = outer radius - padding between them`. A nested corner with the same radius as its parent reads as a defect.
- Vary radius by element class where the brief justifies it. Identical radius on every element is a tell; see references/anti-generic.md.

---

## 6. Elevation

Elevation encodes distance from the base plane and interaction priority. It is not decoration, and every level must earn a use rule.

| Level | Use | Rule |
| --- | --- | --- |
| 0 | Page background | No treatment |
| 1 | Resting surface, cards, panels | Border or background shift |
| 2 | Raised interactive surface, hovered or selected rows | One visible step above level 1 |
| 3 | Sticky or overlaying chrome | Must clear the content it covers, and must not obscure focus per SC 2.4.11 |
| 4 | Modal, dialog | Trap focus, dim the ground beneath |
| 5 | Transient, toast, tooltip | Above everything, never traps focus |

Selection of mechanism follows the display context in B2 and the theme:

- Light themes may carry elevation with shadows.
- Dark themes carry it with surface lightness and a light top edge, since shadows nearly disappear.
- Wall displays, projected views, and print-adjacent contexts carry it with borders, since soft shadows dissolve at distance and in print.

---

## 7. Motion personality

Map B6 register to a duration band and an easing family, then derive every animation from that band. Cost of error in B3 caps the amplitude: the higher the cost, the less the interface should move.

| Register in B6 | Duration band | Easing | Amplitude cap |
| --- | --- | --- | --- |
| Exact, clinical, institutional | 100 to 180ms | Decelerating, no overshoot | 8px, opacity preferred over movement |
| Calm, premium, considered | 240 to 320ms | Gentle symmetric ease | Cross-fade preferred over travel |
| Playful, energetic, consumer | 180 to 260ms | Slight overshoot, small elements only | Free, excluding error and destructive paths |
| Editorial, crafted, atmospheric | 260 to 700ms for hero media, 160 to 240ms for controls | Decelerating on entry | Two bands: slow for content, fast for controls |

Every band ships a reduced-motion variant, without exception. The variant removes transit and keeps the state change: replace movement with a 100 to 150ms opacity change, set travel to zero, and remove parallax and view-scaling effects completely rather than shortening them. See foundations section 9.3.

---

## 8. Microcopy voice

Register in B6 sets sentence shape, person, and terminology. Domain in B3 sets which terms are fixed.

| Register | Sentence shape | Person | Terminology |
| --- | --- | --- | --- |
| Exact, clinical | Short, imperative, one clause | Second person implied; no first person plural | Exact domain terms, never simplified; units always stated |
| Warm, consumer | Moderate length, complete sentences | Second person, direct | Everyday words for domain terms, with the domain term on first use |
| Expert tool | Noun-phrase labels; no explanatory sentences in the primary path | None; labels name objects | Domain abbreviations accepted where standard |
| Editorial, atmospheric | Varied length, deliberate rhythm | Second person or none | World or brand vocabulary in narrative text only |

Rules that never bend, regardless of register:

- A button names its action and its object: "Archive request", never "Submit" or "OK".
- A destructive confirmation restates the object and the consequence, and its action button names the destruction.
- Error text says what to do next, per foundations section 10.2.
- The transaction path stays plain. Register lives in headings, narrative, and empty states; a payment, consent, or deletion step uses the plainest available wording even when the rest of the product does not.

---

## 9. Token block format

Publish the System spec as CSS custom properties. Every token carries the measured value where a check applies and a trace comment naming the B-ID that produced it.

```css
:root {
  /* TYPE - <B-ID trace> */
  --font-display: "<class descriptor>", <generic family>;
  --type-base: <px>;              /* trace: why this and not the working default */
  --type-ratio: <ratio>;          /* trace: level count from B1 */

  /* COLOR - <B-ID trace> */
  --c-text: <hex>;                /* <ratio>:1 on --c-bg */
  --c-border-strong: <hex>;       /* <ratio>:1 on --c-bg - SC 1.4.11 */

  /* SPACE - <B-ID trace> */
  --space-base: <px>;

  /* MOTION - <B-ID trace> */
  --motion-base: <ms>;
}

@media (prefers-reduced-motion: reduce) {
  :root { /* the reduced variant for every animated token */ }
}
```

---

## 10. Worked contrast: one method, two products

The same seven steps applied to two unlike products. Read the divergence as the output of the method, and read each comment as the trace.

### 10.1 Brief extracts

**Product A: Triage Board, a clinical acuity queue.**

- B1: rank incoming patients by acuity and hold the queue for a shift.
- B2: triage nurses, expert, 10-hour shifts, constant return, shared desktop workstations plus a wall display at about 3 metres and a tablet for bedside re-check.
- B3: emergency medicine; a missed high-acuity patient causes physical harm.
- B5: hospital institutional blue; WCAG 2.2 AA mandated by procurement.
- B6: exact, calm, unmistakable. Never playful, never ambiguous, never decorative.
- B7: the visible difference is that acuity is readable across the room.

**Product B: a storefront for a dark-fantasy card game.**

- B1: present the game, its art, and its price; the job is to evaluate and buy.
- B2: consumer players, evening use, phone-first, occasional visits, low expertise in the product.
- B3: games commerce; an error costs a refund and a lost sale.
- B5: existing card art with desaturated gothic colors, bone and ash neutrals, a blood red accent, square-cornered printed card frames.
- B6: ominous, crafted, tactile. Never corporate, never cheerful, never sterile.
- B7: the storefront must read as part of the game world.

### 10.2 Token set A: Triage Board

```css
:root {
  /* TYPE - B6 exact, unmistakable; B2 expert daily use; B7 read at 3 m */
  --font-ui:   "humanist-sans-large-x-height-tabular", system-ui, sans-serif;
  --font-data: "monospace-disambiguated-0-1-l-I", monospace;
  --type-base:     15px;   /* below the 16px working default: B2 expert daily use, B1 dense queue rows; zoom to 200% verified per SC 1.4.4 */
  --type-ratio:    1.2;    /* six levels from B1: queue, patient, vitals, note, label, caption */
  --type-caption:  13px;
  --type-body:     15px;
  --type-body-lg:  18px;
  --type-h3:       22px;
  --type-h2:       26px;
  --type-h1:       31px;
  --type-acuity:   44px;   /* B7: the acuity numeral is the across-the-room signal */
  --leading-body:  1.45;
  --leading-head:  1.2;
  --measure-note:  60ch;   /* B1 free-text triage notes */

  /* COLOR - B5 institutional blue and mandated AA; B3 harm on error */
  --c-bg:            #FFFFFF;
  --c-surface:       #F5F7F9;
  --c-sunken:        #E8ECF0;
  --c-border-subtle: #D3DAE1;  /* 1.41:1 on bg - separation only, never a control indicator */
  --c-border-strong: #7B8996;  /* 3.58:1 on bg, 3.34:1 on surface - SC 1.4.11 */
  --c-text:          #121820;  /* 17.84:1 on bg, 16.61:1 on surface */
  --c-text-2:        #4C5967;  /* 7.16:1 on bg - AAA held, B2 10-hour shifts */
  --c-text-disabled: #8896A3;  /* 3.03:1 - inactive control, exempt under SC 1.4.3, stated not skipped */
  --c-action:        #0B5CA8;  /* 6.75:1 on bg; white label on fill 6.75:1 */
  --c-action-hover:  #094A88;  /* white label 8.95:1 */
  --c-action-press:  #073A6C;  /* white label 11.47:1 */
  --c-destructive:   #A31220;  /* 7.88:1 in both directions */
  --c-focus-outer:   #0B5CA8;  /* 6.75:1 on the page */
  --c-focus-inner:   #FFFFFF;  /* 6.75:1 on the action fill - two-tone ring clears both grounds */
  --acuity-1:        #8C0D18;  /* 9.61:1 on bg, 8.95:1 on surface; white on fill 9.61:1 */
  --acuity-2:        #8B3B06;  /* 7.70:1 on bg, 7.17:1 on surface */
  --acuity-3:        #635300;  /* 7.59:1 on bg, 7.06:1 on surface */
  --acuity-4:        #17603C;  /* 7.57:1 on bg, 7.05:1 on surface */
  --acuity-5:        #44515D;  /* 8.14:1 on bg, 7.58:1 on surface */
  /* Acuity is the primary value, so the whole ramp is held at or above the 7:1 of
     SC 1.4.6 (AAA) rather than the 4.5:1 AA floor: B7 across-the-room reading and
     B2 shared displays both erode effective contrast at angle and in ambient light.
     B3 + SC 1.4.1: acuity always carries the numeral 1 to 5 and a distinct badge
     outline. Hue is the third channel, never the first. */

  /* SPACE - B2 expert, B1 dense queue */
  --space-base:    4px;
  --space-1: 4px; --space-2: 8px; --space-3: 12px;
  --space-4: 16px; --space-5: 24px; --space-6: 32px;
  --row-height:    32px;   /* compact; hit area padded to the SC 2.5.8 minimum */
  --target-min:    24px;   /* SC 2.5.8 (AA) constant */
  --target-touch:  44px;   /* B2 bedside tablet mode */

  /* SHAPE - B6 exact, institutional; B2 wall display at 3 m */
  --radius-control: 2px;
  --radius-surface: 2px;
  --elev-1: inset 0 0 0 1px var(--c-border-subtle);   /* borders, not shadows: B2 shadows dissolve at 3 m */
  --elev-2: inset 0 0 0 1px var(--c-border-strong);
  --elev-modal: 0 0 0 1px var(--c-border-strong), 0 8px 24px rgb(18 24 32 / 0.24);

  /* MOTION - B6 never playful; B3 peripheral movement pulls attention off the patient */
  --motion-state: 100ms;   /* state changes reach their final readable form within 100ms */
  --motion-base:  160ms;   /* surface transitions that carry no value */
  --motion-ease:  cubic-bezier(0.2, 0, 0, 1);   /* decelerate, no overshoot */
  --motion-travel: 8px;                          /* amplitude cap */
}

@media (prefers-reduced-motion: reduce) {
  :root {
    --motion-state: 100ms;   /* held: the state change must stay perceptible */
    --motion-base: 100ms;    /* opacity only */
    --motion-travel: 0px;
  }
}
```

### 10.3 Token set B: card-game storefront

```css
:root {
  /* TYPE - B6 ominous, crafted; B2 phone-first evening reading */
  --font-display: "high-contrast-serif-sharp-serifs", serif;      /* B5: the card art already carries this letterform */
  --font-body:    "humanist-sans-open-apertures", system-ui, sans-serif;  /* B2: light on dark at small size needs open counters */
  --type-base:      17px;    /* above the 16px working default: B2 evening phone reading; light on dark loses stroke definition */
  --type-ratio:     1.333;   /* four levels from B1: pitch, lore, card detail, price */
  --type-caption:   13px;
  --type-body:      17px;
  --type-h3:        23px;
  --type-h2:        30px;
  --type-h1:        40px;
  --type-display:   54px;    /* display face, headings only; it fails below about 30px */
  --leading-body:   1.6;     /* B1 long-form lore passages */
  --leading-display: 1.1;
  --tracking-display: -0.02em;
  --measure-lore:   66ch;

  /* COLOR - B5 bone and ash neutrals, blood red accent, existing card art */
  --c-bg:            #120E0D;
  --c-surface:       #1C1614;
  --c-raised:        #271F1C;
  --c-border-subtle: #453A34;  /* 1.74:1 on bg - separation only */
  --c-border-strong: #836F64;  /* 4.04:1 on bg, 3.77:1 on surface - SC 1.4.11 */
  --c-text:          #EDE3D6;  /* 15.13:1 on bg, 14.10:1 on surface, 12.75:1 on raised */
  --c-text-2:        #B3A493;  /* 7.90:1 on bg, 6.66:1 on raised */
  --c-action-fill:   #EDE3D6;  /* 15.13:1 boundary on bg; ink label on fill 15.13:1 */
  --c-action-hover:  #DCCFBE;  /* ink label 12.53:1 */
  --c-action-press:  #C4B6A4;  /* ink label 9.66:1 */
  --c-action-ink:    #120E0D;
  --c-rule-blood:    #8C1119;  /* 2.02:1 - card frames and rules only; carries no information */
  --c-error-ink:     #E0666D;  /* 5.75:1 on bg, 4.84:1 on raised - the readable red */
  --c-focus-outer:   #D9A441;  /* 8.53:1 on bg, 7.95:1 on surface */
  --c-focus-inner:   #120E0D;  /* 15.13:1 against the bone action fill */
  --c-warning:       #C08A2E;  /* 6.32:1 */
  --c-success:       #7FA653;  /* 6.84:1 */
  /* Verification finding: the B5 blood red reaches 2.02:1 on the near-black ground, so it
     cannot carry a control boundary or a label. Two repairs were available: lighten it until
     it stops reading as blood, or move it to the frame and rule role the card art already
     gives it and hand the primary action the bone fill. The second holds B5 intact. */

  /* SPACE - B2 consumer, occasional return, phone-first */
  --space-base:   8px;
  --space-1: 8px; --space-2: 16px; --space-3: 24px;
  --space-4: 32px; --space-5: 48px; --space-6: 64px; --space-7: 96px;
  --target-min:   48px;   /* B2 phone-first; platform convention 44 to 48 units, above the SC 2.5.8 constant of 24 */

  /* SHAPE - B5 square-cornered printed card frames */
  --radius-control:    4px;
  --radius-card-frame: 0px;   /* B5: the physical card frame is square; matching it is the world cue */
  --elev-1: 0 0 0 1px var(--c-border-subtle), inset 0 1px 0 rgb(237 227 214 / 0.06);
  /* Dark ground: elevation is carried by surface lightness steps and a light top edge, since
     shadows are close to invisible here. */

  /* MOTION - B6 crafted and atmospheric; B3 low cost of error allows amplitude */
  --motion-fast:     160ms;   /* controls */
  --motion-base:     260ms;   /* card reveal */
  --motion-slow:     700ms;   /* hero art cross-fade only */
  --motion-ease-out: cubic-bezier(0, 0, 0.2, 1);
  --motion-ease-in:  cubic-bezier(0.4, 0, 1, 1);
  --motion-travel:   8px;
}

@media (prefers-reduced-motion: reduce) {
  :root {
    --motion-base: 160ms;
    --motion-slow: 160ms;
    --motion-travel: 0px;
  }
  /* Hero parallax is removed entirely rather than shortened: foundations section 9.4 ranks
     multi-layer parallax as highest vestibular risk. */
}
```

### 10.4 Divergence table

| Decision | Triage Board | Card storefront | Trace |
| --- | --- | --- | --- |
| Body size | 15px, below the working default | 17px, above the working default | B2 expert density versus B2 evening phone reading on a dark ground |
| Families | One sans plus a monospace for data | A display serif plus a body sans | B6 exact versus B6 ominous and crafted; B5 card art in the second |
| Scale ratio | 1.2 across six levels | 1.333 across four levels | B1 hierarchy depth |
| Palette origin | B5 institutional blue | B5 bone, ash, blood from the card art | Both from B5, producing opposite results |
| Primary action | Blue fill, white label | Bone fill, near-black label | Contrast verification rejected the brand red as a fill on the dark ground |
| Semantic encoding | Numeral, badge outline, then hue | Text label, then hue | B3 harm on error forces three channels in the first |
| Base unit | 4px | 8px | B2 expertise and B1 record volume |
| Target size | 24px minimum, 44px in tablet mode | 48px | B2 device and input model |
| Radius | 2px everywhere | 4px on controls, 0px on card frames | B6 institutional versus B5 square printed frames |
| Elevation | Borders | Surface lightness and a light top edge | Wall display at 3 m versus a dark ground |
| Motion | 120 to 160ms, 8px cap, no overshoot | 160 to 700ms in two bands | B3 cost of error caps amplitude in the first |
| Microcopy | "Assign bay 4"; "Acuity 2 of 5. Reassess within 10 minutes." | "The dead keep their bargains." with "Buy for $4.99" | B6 register; the transaction path stays plain in both |

Neither token set would work for the other product, and neither came from a trend. That is the test the method has to pass.

### 10.5 Handoff to the domain pass

Step 4 output is provisional until Step 5 checks it against the matching playbook in references/domains.md. Carry the open items forward rather than presenting the token set as final.

For the Triage Board, two items go to the clinical playbook:

- The acuity ramp carries five meaning-bearing hues, above the playbook working default of three per view. Record it as a deviation with the reason: the five-level acuity scale is the domain's own instrument, and collapsing it to three would misreport clinical state. The playbook's own deviation record is the right place for this.
- Body text at 15px sits above the playbook floor of 14px and below its 16px rule for viewing beyond 60 cm. The workstation is inside that distance; the wall display at 3 metres is a separate surface and carries the acuity numeral at 44px, inside the playbook glanceability band. Confirm both distances with the product owner and record the answer in B2.

For the storefront, one item goes to the commerce playbook: the register in B6 asks for atmosphere, and the playbook forbids manufactured urgency. The rule in section 8 already resolves it by holding the transaction path plain, and the Critique gate confirms it against AG-P4 in references/anti-generic.md.
