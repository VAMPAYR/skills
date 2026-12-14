# Anti-generic

The full tell catalog. Load this file at Step 7, with references/critique.md, before any delivery.

A tell is a design decision that appears on every product regardless of what the product is. Tells are cheap to produce and expensive to notice, because each one looks acceptable on its own. The catalog exists so the critique gate finds them by name instead of by feel.

## Two causes

Every tell in this catalog comes from one or both of these:

- **Template gravity.** Starting material carries a shape. A starter theme, a component library demo, a page builder, or a screenshot of a well-known product all arrive with a layout, a radius, a shadow, and a section order already chosen. Work that begins there ends there unless a decision pushes it away.
- **Model priors.** A generation model reproduces what was most frequent in what it learned from. The most frequent design on the public web is the current template default, so an ungrounded request returns that default with high confidence. The pull is toward the average, and the average is by definition what every product already looks like.

Neither cause is a reason to reject a value. Both are reasons to require a trace. See "When a default is acceptable" at the end of this file.

## How to use the catalog

Each entry carries five parts:

- **Looks like.** The observable form.
- **Why it appears.** Which of the two causes produced it.
- **Detect.** A concrete check that returns a yes or a no.
- **Escape.** The rule that replaces it.
- **Acceptable when.** The narrow condition under which it survives, where one exists.

Cite tells by ID in the Critique report. Each finding names the ID, the severity, and either the fix applied or the written acceptance reason.

## Relation to the four inline tells in core/workflow.md

| Inline tell in core/workflow.md | Catalog entries that expand it |
| --- | --- |
| Trend-default stack | AG-S1, AG-S2, AG-C1, AG-T1 |
| Interchangeable layout | AG-L1, AG-L2 |
| Purple-gradient sameness | AG-C1 |
| Adjectives without decisions | AG-R1 |

---

## Layout

### AG-L1 The hero, three cards, quote strip scaffold

- **Looks like.** A full-width hero with a centered heading, a subheading, and two buttons; three feature cards of equal size below it; a strip of quotations; a repeated call to action; a large footer. Always in that order, whatever the product sells.
- **Why it appears.** Template gravity and model priors together. It is the single most reproduced page shape in existence, so it is both the default starting file and the highest-probability generation.
- **Detect.** Write the section order as a list, remove the words specific to this product, and check whether the remaining list describes the last five pages produced. Count the feature cards: three is a suspicious number because it comes from the grid rather than from the product.
- **Escape.** Order sections by the question the visitor asks next, taken from B1, B2, and B7. A tool whose first objection is trust opens with proof; a product whose first objection is fit opens with the specific case it fits; a product whose value is visible opens with the product itself in use. Let the number of features be the number of features. Two gets two, seven gets a list.
- **Acceptable when.** Never as a starting shape. The order may end up similar after a real derivation, in which case the trace records why each section sits where it does.

### AG-L2 Uniform centered sections on one 12-column grid

- **Looks like.** Every section is the same width, centered, with the same vertical padding, all snapped to the same 12-column grid. The page has one rhythm from top to bottom.
- **Why it appears.** Template gravity. The 12-column grid is the default in most frameworks, and centered sections need no decisions.
- **Detect.** Screenshot the full page and view it at a small size. Measure the section widths and the vertical gaps. Uniformity across every section, with no full-bleed and no asymmetry, confirms the tell.
- **Escape.** Derive the grid from content shape using the layout table in references/craft.md. Vary section width by content type: a data table wants full width, a paragraph wants the measure cap, a media block may bleed. Vary vertical spacing by the size of the transition between sections.
- **Acceptable when.** A shared component library across many teams fixes one grid, recorded as a constraint under B5. Even then, section width and vertical rhythm still vary by content.

---

## Style

### AG-S1 Glass blur by default

- **Looks like.** Translucent panels with a background blur on navigation bars, cards, modals, and sidebars, on any background.
- **Why it appears.** Template gravity from platform default components, plus model priors from a period when the effect was the marker of a current design.
- **Detect.** For each blurred surface, name what the user gains from seeing the content behind it. When the answer is "depth" or "it looks current", the tell is present. Then check the text on the blurred surface against a worst-case background, since the ratio changes with whatever scrolls beneath.
- **Escape.** Use translucency where the layer relationship matters: a bar over scrolling content where the user benefits from knowing content continues beneath. Everywhere else use an opaque surface from the elevation model in references/craft.md. Any translucent surface carrying text needs a solid scrim behind the text so SC 1.4.3 holds against every possible background.
- **Acceptable when.** The overlay sits above moving or scrolling content and the relationship is the information. State that reason in the System spec.

### AG-S2 Identical border radius on every element

- **Looks like.** The same radius value on buttons, inputs, cards, modals, images, avatars, badges, and tooltips. Frequently 8 pixels, frequently applied by a single token.
- **Why it appears.** Template gravity. One radius token is the least work and the fewest decisions.
- **Detect.** List every element class and its radius. One value across all classes confirms the tell. Check nesting: a card and its inner image sharing a radius is a geometry error as well as a tell.
- **Escape.** Derive radius by register from the radius table in references/craft.md, then vary it by element size and by element class. Apply the nesting rule: `inner = outer - padding`. Give at least one element class a deliberately different radius where the product justifies it, such as a frame that matches a physical artifact the product represents.
- **Acceptable when.** A register that calls for uniform geometry, such as strictly institutional or engineered work, may hold a single small radius. Name it as a decision and cite B6.

---

## Color

### AG-C1 Gradient on dark, and palettes chosen from fashion

- **Looks like.** A near-black background, a violet-to-blue or violet-to-pink gradient on headings, buttons, and glow effects, one saturated accent, and a faint grid or noise texture. Interchangeable across products.
- **Why it appears.** Model priors above all. It is the highest-frequency treatment in recent public design work, so an ungrounded color request returns it.
- **Detect.** Ask where each hue came from. A palette that cannot name a fact in B5 or a convention in B3 as its origin fails. A second check: replace the gradient with a flat fill from the same family. When nothing is lost except a sense of being current, the gradient carried no meaning.
- **Escape.** Derive the seed from B5 brand facts or B3 domain conventions, per the color section of references/craft.md. Build the neutral ramp first and confirm the hierarchy reads in grayscale. Use a gradient only where it encodes something: a value scale, a temporal direction, a physical material the product represents.
- **Acceptable when.** The brand in B5 owns the gradient, or the domain gives the hue meaning. Then it is derived rather than borrowed.

---

## Type

### AG-T1 The same two typefaces on every product

- **Looks like.** The same geometric sans for headings and the same neutral sans for body, on a clinical tool, a game storefront, a bank, and a garden supplier alike. Set at the same weight, with the same scale ratio.
- **Why it appears.** Model priors and template gravity. A small set of families dominates public work, so they dominate both the starting themes and the generated answers.
- **Detect.** Read the three adjectives in B6 and the three anti-adjectives. State which trait of the selected family produces each target adjective and rejects each anti-adjective. A selection that cannot answer for its own traits was not derived.
- **Escape.** Select a class before selecting a family, using the register table in references/craft.md. Let the anti-adjectives in B6 remove classes. Consider a single family across its full weight and width range, which is often stronger than a pairing and never reads as a template.
- **Acceptable when.** B5 names the family as brand property, or the product's rendering context restricts the choice, such as a system font requirement for size or locale coverage. Record the constraint.

---

## Copy

### AG-P1 Emoji-bulleted feature lists

- **Looks like.** Feature rows led by a small pictograph: a rocket for speed, a lock for security, a lightning bolt for performance, a sparkle for anything involving a model.
- **Why it appears.** Model priors. The pattern is heavily represented in public product copy, and the pictographs read as fast to produce.
- **Detect.** Remove every pictograph and read the list. When nothing is lost, they carried no information. Check the pictographs against the register in B6: a decorative sparkle contradicts an exact or serious register directly.
- **Escape.** Use a real icon set drawn in the product's own style, sized and aligned to the type, and only where the icon distinguishes items from each other. When items are not visually distinguishable, drop the icons and lead with the feature name in the heading weight.
- **Acceptable when.** The product's register is informal and the marks are part of a designed set rather than system pictographs. Even then, the mark carries meaning rather than decoration.

### AG-P2 Interchangeable benefit copy

- **Looks like.** Headings and feature text that would fit any product: "Elevate your workflow", "Built for modern teams", "Everything you need, all in one place", "Powerful yet simple".
- **Why it appears.** Model priors. The phrasing is the statistical center of product marketing copy, and it is what an ungrounded request returns.
- **Detect.** The swap test at sentence level: replace the product name with a competitor's and read it again. When it stays true, it says nothing. Second check: count concrete nouns from B1 and B3. Copy with no domain nouns describes no product.
- **Escape.** Write from the specific job in B1, the user in B2, and the difference in B7. Name the task, the artifact, and the outcome in the user's own vocabulary. A heading that a competitor could not honestly print is a heading that says something.
- **Acceptable when.** Never for headings and feature copy. Standard interface strings such as "Save" and "Cancel" are conventions rather than claims, and stay plain.

### AG-P3 Invented testimonials, logos, and metrics

- **Looks like.** Quotations attributed to named people or companies who never said them; customer logo rows for companies that are not customers; figures such as "trusted by 10,000 teams" or "99.9 percent uptime" with no source.
- **Why it appears.** Model priors supply the shape of a social-proof section, and the shape has slots. Filling slots is the default behavior of both a template and a generator.
- **Detect.** For every quotation, name, logo, and number on the page, name where it came from. Anything without a source is fabricated.
- **Escape.** Never generate an attributed quotation, a customer name, or a metric. When the derived layout calls for proof the product does not yet have, either cut the section or replace it with proof that exists: a described use case, a visible product behavior, a published policy. Mark any sample content so it cannot ship silently.
- **Acceptable when.** Never. This is an integrity violation and a legal exposure, separate from being a design tell. It also violates the evidence discipline in core/workflow.md. Treat any occurrence as blocking.

### AG-P4 Manufactured urgency and other dark patterns

- **Looks like.** Countdown timers on offers that do not expire, "only 2 left" counters that never reach zero, dismissal copy that shames the user, pre-checked consent, a confirm button styled as the safe choice when it is the destructive one.
- **Why it appears.** Template gravity from conversion-focused starting material, plus model priors from the heavy presence of these patterns in public commerce.
- **Detect.** For each urgency or scarcity claim, verify the underlying fact. For each dialog, check that the safe option is at least as easy to reach as the risky one, and that no option is preselected in the product's favor. Read every dismissal label as though addressed to the user by name.
- **Escape.** State real constraints plainly, including real deadlines and real stock counts. Make the reversible option the default per the defaults rule in references/foundations.md. Give decline and accept equal visual and physical cost.
- **Acceptable when.** Never. Regulatory exposure is real in several regions and the pattern damages the trust the product depends on.

---

## Imagery

### AG-I1 Decorative stock imagery

- **Looks like.** Photographs of unrelated people in offices, abstract three-dimensional shapes, gradient meshes, generic illustrations of figures with no faces, all sitting next to text they do not illustrate.
- **Why it appears.** Template gravity. The starting material has an image slot, and a slot pulls content toward it.
- **Detect.** Remove every image and read the page. When nothing is lost, the images were filling slots. Second check: name what each image tells the reader that the adjacent text does not.
- **Escape.** Show the product doing the job in B1: real screens, real output, real artifacts from the domain. When no product exists yet, use the domain's own artifacts, such as the forms, instruments, records, or materials the users already work with. When neither is available, remove the image slot and let the layout close.
- **Acceptable when.** The image is the content, as in a portfolio, a media catalogue, or a product whose subject is visual. It then follows the imagery direction rather than filling a slot.

---

## Motion

### AG-M1 Hover-lift on every card

- **Looks like.** Every card rises a few pixels and gains a shadow on hover, whether or not it is interactive.
- **Why it appears.** Template gravity. It ships with most card components and is rarely removed.
- **Detect.** List every element with a hover transform. Check which of them are actually activatable. Any lift on a non-interactive element is a false affordance, which is a usability defect rather than a style question.
- **Escape.** Reserve hover feedback for activatable elements and choose the treatment from the elevation model: a border change, a background shift, or a lift, according to what the elevation levels in references/craft.md already mean. On dark themes prefer a surface lightness change, since shadows nearly disappear. Remember that touch has no hover state, so hover feedback is never the only indication that something is activatable.
- **Acceptable when.** The card is activatable, the lift matches a defined elevation step, and a reduced-motion variant removes the transform while keeping a visible state change.

### AG-M2 Scroll-triggered fade-up on every section

- **Looks like.** Every block on the page fades in and rises a short distance as it scrolls into view, in sequence, on every visit.
- **Why it appears.** Template gravity from scroll libraries bundled into starting themes, plus model priors from its density on the public web.
- **Detect.** Scroll the page a second time and note whether anything is still hidden until it animates. Check whether content is invisible before its trigger fires, which breaks find-in-page, screen readers in some configurations, and any user who scrolls quickly.
- **Escape.** Animate on scroll only where the motion carries meaning, such as a value changing as the reader passes a threshold. Content is present and readable before any animation runs. Every scroll effect ships a reduced-motion variant that shows content immediately, per the mandatory rule in references/foundations.md.
- **Acceptable when.** One deliberate moment on a page, tied to a specific idea, with content readable regardless of whether the animation runs.

---

## Process

### AG-R1 Adjectives without decisions

- **Looks like.** A deliverable that describes itself as clean, modern, intuitive, elegant, or premium, while every concrete value remains the library default.
- **Why it appears.** Model priors. Evaluative adjectives are cheap to generate and cannot be checked, so they fill the space a decision should occupy.
- **Detect.** For each adjective in the deliverable, name the token value it produced. An adjective with no value behind it is decoration on a report.
- **Escape.** Replace each adjective with the decision it was standing in for: the number, the family, the curve, and the B-ID that produced it. Keep register adjectives only inside B6, where they are inputs rather than claims.
- **Acceptable when.** Register adjectives in B6 and in the register-to-value tables, where they name an input to a derivation.

### AG-R2 A direction that would fit any product

- **Looks like.** A Direction memo whose point of view, rejects, and implications would read as true for a project management tool, a clinic, and a games storefront alike.
- **Why it appears.** Model priors toward the general, plus a diagnosis too thin to constrain anything.
- **Detect.** Substitute a different product name into the direction and read it again. When it still holds, the direction contains no diagnosis. Second check: confirm that every direction names a specific default it declines and why.
- **Escape.** Return to Step 2. A direction that fits everything indicates a brief with no edges, most often a thin B3, B6, or B7. Ask the missing questions or state the missing items as labeled assumptions, then derive again.
- **Acceptable when.** Never. core/workflow.md Step 3 requires discarding any candidate that would fit any product.

### AG-R3 Library tokens adopted without derivation

- **Looks like.** A System spec whose scale, palette, spacing, radii, and motion values match a public component library exactly, with no trace annotations.
- **Why it appears.** Template gravity. Adopting a full token set is fast, complete, and internally consistent, which hides that no decision was made.
- **Detect.** Sample five token values and ask which B-ID produced each. Zero traces, or five identical traces, confirms the tell.
- **Escape.** Derive the values with references/craft.md. Where a derived value lands on the library value, keep it and record why the derivation arrived there.
- **Acceptable when.** B5 names the library as a mandated constraint. Then it is a constraint to record, and the design work moves to what the constraint leaves open.

### AG-R4 Restyling working equity without cause

- **Looks like.** A redesign that replaces navigation, terminology, layout, and visual language that users already know, with no finding that any of it was failing.
- **Why it appears.** Template gravity, applied to a whole product. A new starting theme replaces everything it touches, and the replacement looks like progress.
- **Detect.** For every changed element, name the B4 equity item it replaces and the evidence in B8 that it was failing. Changes with no finding behind them are regressions to expert users.
- **Escape.** Deliver the System spec as a delta from the current system, per the redesign output contract. Keep what works, change what fails, and state which is which.
- **Acceptable when.** Evidence in B8 shows the pattern failing, or a constraint in B5 forces the change. Record the evidence.

---

## Distinctiveness sources

Distinctiveness is derived, not invented. Five sources, in order of reliability:

1. **The product's own domain artifacts.** The forms, instruments, records, labels, packaging, tooling, and materials the users already handle carry a visual language the audience reads fluently. A triage board that borrows the geometry of a physical acuity card, a storefront that borrows the frame of a printed game card, an audio tool that borrows the layout of the hardware it replaced.
2. **Brand history.** Real archives, real color values from physical products, real letterforms from existing printed material, real photography the company owns. Traces to B5 and cannot be copied by a competitor.
3. **Content-first layout.** Structure that comes from the actual shape of the content: the real length of the longest name, the real number of features, the real distribution of record counts. Content-derived layout cannot match a template, because templates are derived from nothing.
4. **Editorial type choices.** A typeface selected for a specific trait that produces a specific reading, in an unusual weight, size, or measure, is a decision no default supplies.
5. **Real data as texture.** Actual output, actual records, actual charts from the product, used as visual material instead of abstract graphics. It is accurate, unique to the product, and it demonstrates the product while decorating the page.

---

## The sameness test

Take the finished deliverable, replace the logo with a competitor's, and change nothing else. When it reads as that competitor's product, the design has no fit and the engagement failed.

Run the test at three levels:

- **Page.** Swap the logo and the product name.
- **Direction.** Swap the product name in the Direction memo, per AG-R2.
- **Token.** Swap the palette seed with a competitor's brand color and check how much of the system moves. When nothing else moves, the color was the only product-specific decision.

A pass means at least three decisions become wrong under the swap, and those three trace to B-IDs.

---

## Boundary: over-correction is its own failure

Distinct never outranks usable. The goal is fit, and novelty is not evidence of fit.

Four rules cap the correction:

1. **Convention exists for recognition.** A shopping cart in the top trailing corner, a leading logo that returns home, an underlined link, a form that reads top to bottom: these are learned across every product a user has ever used. Breaking them costs comprehension and returns nothing.
2. **Accessibility constants never yield to distinction.** No register, brand, or direction justifies a failed contrast ratio, an undersized target, a missing focus indicator, or motion with no reduced variant.
3. **Familiarity is equity.** Existing users of an existing product hold learned positions. B4 exists so that equity is identified before it is discarded, per AG-R4.
4. **A distinctive form that slows the primary task is a defect.** Measure distinctiveness where the user is not working: identity, first impression, empty states, marketing surfaces, and moments of pause. Keep the working path conventional and fast.

The correct target is a product that could not be mistaken for another product, and that a new user can operate without instruction.

---

## When a default is acceptable

Defaults are permitted. Undeclared defaults are not.

A default ships when all four hold:

1. It is named in the deliverable as a default rather than presented as a derived decision.
2. It carries the reason it is safe for this product, referencing a B-ID.
3. It sits outside the product's area of distinction in B7. Defaults in the area the design must make visible defeat the engagement.
4. It survives the sameness test, meaning it is not one of the decisions a competitor swap would have to change.

Recorded form, for use in the System spec and the Critique report:

```
Default: 8px base spacing unit.
Reason: B2 mixed audience with moderate return frequency gives no density pressure;
B7 places distinction in the data view rather than in layout rhythm. Safe here.
```

A default recorded this way is a decision. A default that arrives unannounced is a tell.
