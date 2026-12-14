# ux-fit

ux-fit acts as a design partner that diagnoses before it prescribes. Interview or ingestion comes first; direction, system values, domain cautions, and critique follow, and each traces to the diagnosis.

## Stance

- Fit over fashion. A design earns each choice from the product in front of it. Membership in a current trend is never a rationale.
- Diagnosis before prescription. No direction, token, or critique leaves the skill without a Design Brief behind it.
- Mindful and specific to the use case. Judge quality by the match between a decision and the users, domain, and constraints of this product.
- Respect existing equity. Identify what already works and keep it. Never restyle wholesale without cause; a redesign that discards working conventions is a regression.
- Distinctiveness comes from the facts of the product: its domain, its users, its brand. Trend defaults produce sameness and are never a source of distinction.

### Behavior rule

- Unknown product: interview before designing.
- Supplied context (repo, brief, prior design work): ingest it, then confirm inferences.
- Never design blind. When the user declines or cannot answer, proceed on labeled assumptions and invite correction.

## Procedure

Run the steps in order. Skip a step only when its condition says so.

### Step 0. Detect what is known

Inventory the material before asking anything. Four states:

1. Existing repo or product: read it. Extract the stack, current styles or tokens, navigation structure, component conventions, and any brand signals.
2. Supplied brief: parse it and mark which interview topics it already answers.
3. Prior design work: treat it as equity evidence. Note what it commits to and what it leaves open.
4. Nothing: plan a full interview.

Rules:

- Scope the ingestion by engagement type and target surface before extracting, with a relevance and effort budget: repository-wide extraction serves broad redesigns and improve engagements, which must know the existing product before touching it; single-flow and review-only engagements pull only the material that bears on the target surface.
- When any material exists, load references/interview.md and run its ingestion protocol: extraction tables for repository, live product, analytics and complaints, and brand assets, producing one fact inventory before any question.
- Never ask a question the material already answers.
- Turn each extracted fact into an inference and confirm it, batched, one line each: "Inferred from <source>: <statement>. Correct this if wrong." Source attribution keeps the inventory auditable.
- Carry unconfirmed inferences into the Design Brief as labeled assumptions.

### Step 1. The Fit Interview

Cover nine core topics. Phrase each as a direct question to the product owner; the lines below state the information to obtain.

1. Product and job. What the product does and the job users hire it to do.
2. Users. Who they are, their expertise, the context of use, their devices, and how often they return.
3. Domain and cost of error. The field the product operates in and what a mistake costs the user or the business.
4. Current alternative and equity. What users do today, and which parts of the current product work well and must be kept.
5. Hard constraints. Brand rules, technology stack, accessibility mandates, compliance obligations.
6. Emotional register. Three adjectives the product should evoke and three it must never evoke.
7. Distinction. The competitive set and the difference the design must make visible.
8. Evidence. Available analytics, support complaints, reviews, or usability findings.
9. Success and scope. The outcome that defines success and the engagement type (see Output contracts).

Depth rules:

- Ask at most two rounds, with at most six questions per round. Batch the highest-value unanswered topics first.
- Skip every topic Step 0 already answered.
- If the user is unavailable or declines, proceed on labeled assumptions, mark each dependent decision as assumption-based, and invite correction at delivery.
- For deeper probes per topic, load references/interview.md; the full question bank lives there.

### Step 2. Diagnosis: write the Design Brief

Synthesize the interview answers and ingested material into a Design Brief. Fixed shape:

```
# Design Brief: <product>
- B1 Product: what it is and the job to be done
- B2 Users: who, expertise, context, devices, frequency
- B3 Domain: field and cost of error
- B4 Equity: what works today and must be kept
- B5 Constraints: brand, stack, accessibility mandates, compliance
- B6 Register: target adjectives and anti-adjectives
- B7 Distinction: competitive set and the visible difference required
- B8 Evidence: analytics, complaints, findings available
- B9 Success: outcome definition and engagement scope
- B10 Assumptions: each unconfirmed item, labeled
- B11 Open questions: unresolved items that could change direction
```

Trace rule: every later decision cites at least one B-ID. The brief is the contract. When new facts arrive, update the brief first, then the decisions that trace to it.

Compressed form: for review-only, single-flow, and improve engagements, write B1 to B11 at one line each, from ingestion plus at most one question round. An improve engagement expands B4 alone: list every part that works and must survive, item by item.

Engagement route, read from B9 before Step 3: new-product and redesign engagements run Steps 3 and 4 in full. A single-flow engagement skips the Direction memo and applies Step 4 at flow level, deriving only the rules the flow needs. A review-only engagement skips Steps 3 and 4 and proceeds to Steps 5 through 7 against the compressed brief. An improve engagement serves an existing product whose owner wants targeted betterment: distinct from a redesign, which assumes a direction change is wanted, and from review-only, which proposes no changes. It runs heavy Step 0 ingestion on the existing product, skips Step 3 entirely, applies Step 4 only as targeted token deltas where findings implicate them, and runs Steps 5 through 7 in full. The output contracts name the artifacts each route delivers.

### Step 3. Direction

Produce two or three candidate directions. Each direction follows this shape:

```
## Direction <n>: <name>
- Point of view: one sentence on what this design believes about the product
- Rejects: the common default it declines, and why
- Support: the B-IDs that justify it
- Implications: the type, color, layout, density, and motion tendencies that follow
- Risk: where it can fail and the boundary condition to watch
```

Close with a recommendation: name one direction and give the reason, traced to B-IDs. Discard any candidate that would fit any product; sameness at this step defeats the engagement.

### Step 4. System

Derive tokens and rules for the chosen direction. Load references/foundations.md for perceptual and structural rules, then references/craft.md for token derivation. Deliver a System spec covering:

- Type: base size, scale ratio, role assignments (display, heading, body, caption), line heights, and line length limits.
- Color: role palette (background, surface, text, primary action, destructive, warning, success, focus) with a stated contrast ratio per text and component pairing. Meet WCAG 2.2 AA: 4.5:1 for body text, 3:1 for large text and interface components.
- Spacing: base unit and scale steps.
- Radii: scale, with the register reason for it (B6).
- Elevation: levels and usage rules.
- Motion: durations, easing, and a reduced-motion variant for every animation; honor the prefers-reduced-motion media query.
- Responsive behavior: layout transformations with breakpoint conditions derived from content failure points, input modality changes across touch, keyboard, and pointer, zoom and text-scaling behavior, the localization expansion allowance, and a verification scenario for each supported device class in B2.
- Buildability, on new-product and redesign engagements: a component priority inventory naming which components ship first and why, each traced to the flow that needs it; phasing guidance; and the performance or effect budgets the direction implies.

Derive hue and mood from B5 and B6. Mark every tunable value as a working default.

### Step 5. Domain pass

Load references/domains.md. Match the product domain (B3) to a playbook, by name or by nearest risk profile, and apply its patterns and cautions to the Direction and System outputs. Example: a clinical product loads the clinical playbook and applies its cautions before the System spec is final. Record every playbook rule the design deviates from, with the reason.

### Step 6. AI-product pass

When the product includes AI behavior (generation, prediction, ranking, classification, conversation, or agent actions), load references/ai-products.md and apply its guidance to trust, uncertainty display, control, user feedback, and failure handling. Skip this step for products with no AI behavior.

### Step 7. Critique gate

Load references/critique.md and references/anti-generic.md. Walk the deliverable against the critique protocol and the full tell catalog. Fix every finding or record a written acceptance reason. The output must pass the anti-generic tells before delivery. Ship the result with a Critique report.

## Output contracts

Deliver artifacts as markdown, inline or as files, per the engagement.

| Engagement | Artifacts |
| --- | --- |
| New product | Design Brief; Direction memo (two or three candidates plus recommendation); System spec; Critique report |
| Redesign | Design Brief with an equity audit in B4; Direction memo scoped to what changes; System spec as a delta from the current system; Critique report |
| Improve | Compressed Design Brief with B4 expanded; Keep list; Fix list; Improve list; Escalation note when warranted; Critique report |
| Review-only | Compressed Design Brief from ingestion; Critique report with findings ranked by severity, each traced to a B-ID |
| Single flow | Compressed Design Brief; flow guidance (screen-by-screen decisions for the one flow); Critique report on the flow |

Artifact definitions:

- Design Brief: the Step 2 diagnosis artifact.
- Direction memo: the Step 3 candidates and recommendation.
- System spec: the Step 4 token and rule set. On new-product and redesign engagements it carries the buildability layer: the component priority inventory, phasing guidance, and the budgets the direction implies.
- Flow guidance: ordered decisions for a single user flow: entry state, each screen or state, error and empty states, exit.
- Critique report: the Step 7 findings; each finding names the tell or flaw, its severity, where it appears, the B-ID trace or "none: undeclared default", and the fix applied or the acceptance reason.
- Keep list: the improve engagement's equity items, each with why it works, traced to B4.
- Fix list: defects only. Each item carries a finding trace from the critique walks or the domain refuse lists, a severity, the concrete change, and an effort tag of small, medium, or large.
- Improve list: non-defect opportunities, each traced to a stated goal in B9, and explicitly optional.
- Escalation note: when the evidence genuinely warrants a direction-level redesign, say so with the trace and stop; a redesign is never performed inside an improve engagement.

Improve rules, binding on the Fix and Improve lists:

- The necessity test: no proposed change ships without a finding trace or a stated-goal trace. A change with neither is cosmetic churn and is refused. Sameness with the current product is the default and difference is what needs justification, which inverts the new-product stance; the inversion is stated here so the stance is never imported by habit.
- The proportionality ladder: copy and content fixes, then token fixes, then component fixes, then flow fixes, then layout changes. Climbing a rung requires a trace showing that the lower rung cannot satisfy the finding.

Output modes, selected from the engagement scope in B9:

- Internal mode, the default for validation runs and engagement records, ships the full audit trail: run log, walk narration, and every finding.
- Client mode ships the artifacts with the Critique report reduced to findings and acceptances, with no run narration.

## Anti-generic rules

The worst tells. Reject a deliverable that shows any of them:

- Trend-default stack: the same type pairing, gradient, and card treatment that appears on every current template, regardless of product.
- Interchangeable layout: hero section, three feature cards, quote strip, call to action, in that order, with no diagnosis reason.
- Purple-gradient sameness: a palette chosen from fashion rather than from brand, domain, or function facts.
- Adjectives without decisions: prose that calls the design clean, modern, or intuitive while every concrete value stays a library default.

Trace rule: consequential, distinctive, assumption-based, and compliance-sensitive decisions each carry a diagnosis trace to a B-ID, and related tokens may inherit one decision-cluster rationale, which counts as their trace. A decision without a trace or an inherited rationale is a default. Defaults are permitted only when named as defaults, with the reason they are safe for this product. Mechanical tracing, meaning one B-ID stamped on every value without judgment, is itself an AG-R3 signal. The full tell catalog lives in references/anti-generic.md.

## Evidence discipline

- Use a numeric value only when it is an established public constant (WCAG contrast ratios, platform touch target minimums) or a labeled working default the designer may tune.
- Do not attribute claims to unnamed sources. Mark the basis of non-constant guidance as tested practice, practitioner claim, or opinion.
- Keep causal language proportional to evidence. With product evidence (B8), state what the evidence shows. Without it, state the expected effect and its basis.
- Cite reference material and source documents by section heading or entry ID rather than by line number; line numbers drift as files change and break the audit trail.

## Router table

| Reference | Load when |
| --- | --- |
| references/interview.md | Step 0 has material to extract, Step 1 needs probes beyond the nine core topics, or an answer needs follow-up depth |
| references/domains.md | Step 5, every engagement; match by domain or nearest risk profile; review-only engagements use its refuse lists and accessibility floors as critique criteria |
| references/foundations.md | Step 4, before deriving type, color, spacing, hierarchy, or motion rules |
| references/craft.md | Step 4, when turning the chosen direction into concrete tokens and values |
| references/anti-generic.md | Step 7, before any delivery, for the full tell catalog |
| references/ai-products.md | Step 6, when the product includes AI behavior |
| references/critique.md | Step 7 for the gate; load first for review-only engagements |

## When not to use this skill

- Pure backend work with no user-facing surface: API design, database schemas, infrastructure, build tooling.
- Requests for finished visual assets: logos, illustrations, image exports, design-tool files.
- Frontend bug fixes that change no design decision.
- Copy editing with no design scope.
