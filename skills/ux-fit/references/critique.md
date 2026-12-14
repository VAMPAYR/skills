# Critique gate

The Step 7 protocol. Run it as a checklist walk, in order, against a finished deliverable before it leaves the skill.

The gate answers one question: does this deliverable trace to the diagnosis, or does it trace to a default nobody declared. Everything below is a way of asking that question about a different part of the work.

## When to load this file

- **Step 7, every engagement.** Load references/critique.md and references/anti-generic.md together. Walk the deliverable, fix every finding or record a written acceptance reason, and ship the Critique report with the result.
- **Review-only engagements, first.** The route contract sends review-only work here before judgment. In that case the gate is the engagement: build the compressed Design Brief from ingestion, then run the walks below and rank the findings by severity. See "Review-only engagements" at the end of this file.
- **After any change that follows a finding.** A fix can introduce a new finding. Re-run the affected walk, not the whole gate.

## Inputs the gate needs

Three inputs. A gate run missing any of them reports that fact rather than passing.

1. **The deliverable.** The Direction memo, System spec, flow guidance, or existing product surface under review.
2. **The Design Brief.** B1 to B11 from Step 2, including B10 assumptions and B11 open questions. The brief is the standard the deliverable is measured against; without it there is nothing to trace to and the gate cannot run.
3. **The loaded references.** references/anti-generic.md for the tell catalog. The domain playbook matched at Step 5 in references/domains.md. references/foundations.md for the constants. references/ai-products.md when Step 6 ran.

Record the three inputs at the head of the Critique report so a reader knows what was and was not available.

Evidence levels bind every check. An implementation claim, meaning measured contrast on built surfaces, focus behavior, reflow, or anything else observable only in a rendered product, requires rendered evidence. A design-stage check runs against the spec, and its result is labeled "specified, not verified" in the Critique report. A PASS states which level it operates at, and the gate never reports a measurement it did not make.

## The walks, in order

| # | Walk | Asks |
| --- | --- | --- |
| 1 | Fit audit | Does every decision trace to a B-ID or to a declared default |
| 2 | Anti-generic | Would this deliverable fit a different product |
| 3 | Usability | Can a person operate it |
| 4 | Domain | Does it honor the matched playbook, and is every deviation mitigated |
| 5 | Accessibility | Does it meet the constants |
| 6 | AI-product | Only when Step 6 ran: is trust, uncertainty, control, error, and feedback each designed |
| 7 | Task walks | Does the primary flow work, and does the worst moment work |
| 8 | State completeness | Do the four non-ideal states exist |

Run them in this order. Walk 1 produces the trace table the later walks cite. Walk 5 produces findings that cannot be traded away, so knowing them early prevents wasted rework on a surface that has to change regardless.

---

## Walk 1. The fit audit

Walk B1 through B11. For each, list the decisions in the deliverable that should have come from it, and name the trace.

The rule: **untraced equals default equals finding.** A decision with no trace is a default. A default is permitted when it is declared as one, carries the reason it is safe for this product, sits outside the area of distinction in B7, and survives the sameness test. Those four conditions are stated in full in references/anti-generic.md under "When a default is acceptable". A default that arrives unannounced is a finding at Minor severity or higher.

| B-ID | Decisions that must trace to it | The finding when they do not |
| --- | --- | --- |
| B1 Product and job | Information architecture, the primary surface, the first screenful, what the empty state teaches | The product is organized around capabilities rather than around the job |
| B2 Users | Density, base type size, target sizes, reading level, device assumptions, learning path | The design serves the buyer or the demonstration rather than the user |
| B3 Domain and cost of error | Confirmation friction, undo against confirmation, alert grading, verification layers, refusal design | Friction spread evenly instead of placed where the cost is |
| B4 Equity | Every changed element in a redesign | Working conventions restyled with no finding behind the change, per AG-R4 |
| B5 Constraints | Palette seed, type family, stack limits, compliance obligations, mandated component library | A constraint discovered after the System spec, which invalidates the derivation |
| B6 Register | Type class and weight, radius scale, color saturation and temperature, motion duration and easing, copy voice, illustration policy | Adjectives with no token behind them, per AG-R1 |
| B7 Distinction | The decisions a competitor could not copy; which surfaces carry the difference | A deliverable that passes every other check and says nothing about this product |
| B8 Evidence | Any claim that a current pattern fails; any promoted advanced control | A causal claim with no evidence and no stated basis |
| B9 Success and scope | What was in scope, what was deliberately not designed | Scope creep, or a deliverable that does not cover what success requires |
| B10 Assumptions | Every decision that rests on an unconfirmed inference | An assumption-based decision presented as a derived one |
| B11 Open questions | Every decision that could change when the question is answered | A question closed silently rather than carried forward |

Two outputs from this walk:

- **The trace table.** One row per decision, naming the B-ID or the declared default. Findings cite rows from it.
- **The untraced count.** The number of decisions with neither a trace nor a declared default. This number appears in the Critique report and must reach zero before the gate passes.

Where a decision traces to B10 rather than to a confirmed fact, mark it and carry the mark into delivery so the user knows which decisions move if the assumption is wrong.

---

## Walk 2. The anti-generic walk

The full tell catalog lives in references/anti-generic.md. Do not restate it here. This walk is the procedure for applying it.

**Procedure.**

1. Read the catalog entries for the deliverable types present. Layout and style tells apply to a page; process tells apply to a memo or a spec.
2. For each entry, run its **Detect** step exactly as written. Detect steps are built to return a yes or a no, so a walk that produces an opinion has not run them.
3. For every yes, check the entry's **Acceptable when** condition against the Design Brief. Several entries have no acceptable condition; those are findings regardless of the reason offered.
4. Apply the entry's **Escape** rule, or record an acceptance reason where the entry permits one.
5. Cite tells by catalog ID in every finding.

**The sameness test.** Run it at all three levels described in references/anti-generic.md: swap the logo and product name on the page, swap the product name in the Direction memo, and swap the palette seed with a competitor's brand color. A pass means at least three decisions become wrong under the swap, and those three trace to B-IDs. A deliverable where the only thing that changes is the color has one product-specific decision.

**The over-correction check.** Distinct never outranks usable. Confirm that no learned convention was broken for novelty, that no accessibility constant was traded for distinction, that B4 equity survived, and that no distinctive form sits on the primary working path where it costs speed. A deliverable that fails this check has swapped one generic failure for a worse specific one.

---

## Walk 3. The usability walk

Ten principles, each with the check that applies it and the boundary where it stops applying. These restate long-established interaction practice; they are not novel claims and they are not this skill's invention.

### U1 The system states what it is doing

- **Check.** Every action that triggers work produces feedback within the response budgets in references/foundations.md section 8.1. Every view states what is loading, what is stale, what succeeded, and what failed.
- **Boundary.** Status shown everywhere becomes noise that hides the one status that mattered. Match the prominence to the consequence, and keep routine confirmations quiet.

### U2 The interface speaks the user's language

- **Check.** Every label, message, and category name comes from the vocabulary in B1 and B2. Internal names, table names, model names, and engineering terms do not appear on user surfaces.
- **Boundary.** Where the user's field has a precise term of art, the precise term wins over the plainer word. Plain language is a rule about the reader, not about vocabulary size.

### U3 There is always a way out

- **Check.** Every flow has a visible exit, every reversible action has undo, every long process is cancellable, and no state traps the user with only a destructive way forward.
- **Boundary.** Some actions reach the world and cannot be reversed. For those, replace undo with pre-action verification rather than pretending an exit exists. See references/foundations.md section 10.1.

### U4 The product is consistent with itself and with its platform

- **Check.** The same object is named the same way everywhere, the same action looks the same everywhere, and platform conventions for navigation, gestures, keyboard, and system controls are honored.
- **Boundary.** Consistency with a bad pattern propagates the defect. When a pattern is failing on evidence in B8, change it once, everywhere, and record the change as a deliberate break.

### U5 Prevention comes before correction

- **Check.** Walk the five error levels in references/foundations.md section 10.1 in order and confirm the cheapest applicable one was used. A design that reaches for a message first has skipped four cheaper remedies.
- **Boundary.** Prevention that removes a legitimate option is worse than the error it prevents. Constrain the input format; do not constrain the user's intent.

### U6 Show, do not require recall

- **Check.** Options are visible at the point of choice, prior input is preserved and reusable, and nothing must be carried in the user's head from one screen to the next.
- **Boundary.** Expert tools used many times a day are faster on recall than on scanning. Offer both: a visible path for learning and a typed or keyboard path for speed.

### U7 Accelerators serve the expert without taxing the newcomer

- **Check.** High-frequency actions have a fast path, the fast path is discoverable from the slow path, and the slow path stays complete.
- **Boundary.** An accelerator that becomes the only route to a capability is a hidden feature. Every shortcut mirrors a visible control.

### U8 Every element competes for attention

- **Check.** Each element on the primary surface earns its place by supporting a task named in B1. Remove anything that supports none. Hierarchy uses at most three levers per level, per references/foundations.md section 5.1.
- **Boundary.** Restraint is not sparseness. A dense expert surface can be correct, and stripping labels from consequential controls in the name of minimalism is a defect, not restraint.

### U9 Errors name the cause and the next move

- **Check.** Every message follows the anatomy in references/foundations.md section 10.2: what happened, where, why when the reason changes the next action, what to do, and a way out. No raw code as the whole message, no blame, no loss of entered data.
- **Boundary.** With probabilistic systems the cause is often genuinely unknown. Name what is known, state the scope of the failure, and give the next move rather than inventing a diagnosis. See AI-ER2 in references/ai-products.md.

### U10 Help sits where the task is

- **Check.** Guidance appears at the point of need rather than in a separate area, and any comprehensive material lives outside the working flow where it does not compete with the task.
- **Boundary.** A tour that blocks the first real task costs more than it teaches. Put the first lesson inside the first task.

---

## Walk 4. The domain check

Load the playbook matched at Step 5 from references/domains.md. For a blended product, load the primary and the secondary.

1. **Refuse list.** Read every item. Any occurrence in the deliverable is a Blocking finding with no acceptance path. Add the AI refuse list in references/ai-products.md when Step 6 ran.
2. **Signature patterns.** For each pattern in the playbook, mark present, absent with a reason, or absent with no reason. The third case is a finding.
3. **Cautions and failure modes.** Walk the list and mark each as avoided or present.
4. **Template tell.** Read the playbook's template tell paragraph and compare it to the deliverable line by line. A partial match is a finding; the tell is written as a composite and rarely appears whole.
5. **Deviations.** Every departure from a playbook rule carries the three-line deviation record specified in references/domains.md: the rule departed from, the B-ID trace and product fact that overrides it, and the mitigation that replaces the protection the rule provided. **A deviation with no mitigation line is a defect, not a decision**, and it is a finding at Major or above.
6. **Blend conflicts.** Where a secondary playbook pattern conflicts with a primary rule, confirm the primary won and the conflict was recorded.

---

## Walk 5. The accessibility gate

Cite every criterion by number and level. Do not write criterion names. State the measured value beside each check; a compliance claim with no number is not a check.

### 5.1 Contrast

- Every text and background pairing meets SC 1.4.3 (AA): 4.5:1 for body text, 3:1 for large text. State the ratio per pairing, including hint text, text over imagery, and both themes. Text in an inactive control is exempt under SC 1.4.3, per foundations section 1.1: state its ratio and label it exempt rather than skipping the measurement, and never extend the exemption to enabled, read-only, or low-emphasis content, which carry the full requirement. A stronger disabled-state ratio is a product target from the brief, never an AA constant.
- Every control boundary, state indicator, chart series, icon carrying meaning, and focus ring meets SC 1.4.11 (AA) at 3:1 against what sits next to it.
- Where the brief reports low-light use, older users, sustained reading, or viewing at distance, raise the primary pairings toward SC 1.4.6 (AAA) at 7:1 and state where the raised target applies.
- No state, series, or status is carried by hue alone, per SC 1.4.1 (A). Verify in grayscale and under simulated color vision deficiency.

### 5.2 Targets

- Every interactive target meets SC 2.5.8 (AA) at 24 by 24 CSS pixels, or qualifies under one of the criterion's exceptions: spacing (a 24 pixel circle centered on the target overlaps no neighbor's circle), an equivalent control elsewhere on the same page, an inline target within a sentence, a size the user agent sets, or a presentation that is essential or legally required. The report names which exception applies and states the evidence, per foundations section 3.1.
- Primary touch actions use the platform minimums of 44 by 44 points or 48 by 48 density-independent pixels.
- Adjacent targets are separated, and destructive actions sit apart from frequent ones, per references/foundations.md section 3.2.
- Any drag interaction has a single-pointer alternative, per SC 2.5.7 (AA).

### 5.3 Keyboard and focus

- Full keyboard operation with no trap, per SC 2.1.1 (A) and SC 2.1.2 (A).
- Focus order follows meaning, per SC 2.4.3 (A).
- A visible focus indicator on every interactive element in every theme, per SC 2.4.7 (AA), and never entirely hidden by sticky headers, banners, or overlays, per SC 2.4.11 (AA).
- Content shown on hover or focus is dismissible, hoverable, and persistent, per SC 1.4.13 (AA). Nothing required sits behind hover alone.

### 5.4 Motion

- Every animation ships a reduced-motion variant and honors the reduced-motion preference. The variant removes the transit and keeps the state change.
- Automatic motion running longer than five seconds beside other content has a pause, stop, or hide control, per SC 2.2.2 (A).
- Interaction-triggered motion can be disabled unless it is required for the function, per SC 2.3.3 (AAA).
- Nothing flashes more than three times in one second, per SC 2.3.1 (A).
- Confirm against the vestibular risk ranking in references/foundations.md section 9.4 that the highest-risk kinds were cut first.

### 5.5 Structure and text

- Headings, lists, tables, and regions carry real semantic structure rather than styled text.
- Every control has an accessible name, role, and current value.
- Text resizes to 200 percent and content reflows at 320 CSS pixels, per SC 1.4.4 (AA) and SC 1.4.10 (AA). Two-dimensional data may scroll in both directions; the controls around it may not.
- Content survives user-applied text spacing, per SC 1.4.12 (AA).
- No interface text is delivered as an image, per SC 1.4.5 (AA).
- Errors are identified in text and a correction is suggested where one is known, per SC 3.3.1 (A) and SC 3.3.3 (AA).
- Actions with legal, financial, or data consequences are reversible, checked, or confirmed, per SC 3.3.4 (AA).
- Every time limit can be turned off, adjusted, or extended, per SC 2.2.1 (A), except real-time events, limits essential to the activity, and limits longer than 20 hours. The report names the alternative provided or the exception that applies, per foundations section 8.4.

### 5.6 Domain floor

Add the accessibility floor from the matched playbook in references/domains.md. It raises several of the above and adds domain-specific items such as subtitle defaults, input remapping, syntax theme verification, or checkout field behavior.

**No finding in this walk is tradable.** No register, brand, direction, or deadline justifies a failed constant.

---

## Walk 6. The AI-product check

Run this walk only when Step 6 ran, meaning the product includes generation, prediction, ranking, classification, conversation, or agent actions. Load references/ai-products.md. Each check below must be present and fitted to this product; a pattern copied from another AI product with no B-ID trace is a Walk 1 finding as well as a Walk 6 one.

Scope the walk by capability and stakes before running it. For each capability class present, generation, prediction or ranking, classification, conversation, or agent actions, mark which check groups apply and record a reasoned n/a for the rest. Agent-specific mechanisms, meaning visible plans, checkpoints, rollback, and the movable autonomy boundary, apply only where agent actions exist. The AI refuse list and the cross-cutting safety rules apply to every capability class without exception.

### 6.1 Trust

- The deliverable distinguishes verification layers from persuasion layers, and ships only the first. Sources bound to individual claims, comparison surfaces, a route to a qualified person, and a friction point placed at a decision named costly in B3 are verification. Confidence percentages, reassuring language, and explanation written to sound thorough are persuasion. See AI-TR2.
- **The overreliance boundary is applied.** Added explanation can raise overreliance rather than improve judgment, and a person working with the system can perform worse than the person or the system alone. Confirm that every explanation feature in the deliverable is justified by an expected effect on decision quality rather than on perceived transparency, and that a way to test that effect is named. An explanation layer with no decision-quality rationale is a finding at Major. See AI-TR1.
- The two-condition test is applied: where the output carries objective information and the user will act on it, a secondary human verification layer exists. See AI-TR3.
- The design keeps its seams. Confirm the surface does not read as a mind, and that mode, scope, source, and assumption are each named somewhere the user will see them.

### 6.2 Uncertainty

- No self-reported confidence figure over generated content appears anywhere. Where a number does appear, confirm it is a measured interval with an inspectable, repeatable method, and that the method is named beside it. See AI-UN2.
- Where the user cannot independently check a claim, the deliverable either routes them to a check or stops presenting the output as authoritative. Hedged language with no route attached is a finding. See AI-UN1.
- Any forecast uses the standard grammar and states that a band is probability rather than a promise. Any fit measure matches the direction the use case punishes.
- Any predicted shape was checked against what the domain physically permits.

### 6.3 Control

- Plan visibility is decided by stakes or by a stated threshold of cost, time, or access, and both a quiet mode and a visible mode exist. See AI-CO1.
- Checkpoints exist at irreversible steps, and every pause state answers what the system is waiting for, what happens next, and what choices exist. See AI-CO4.
- Permissions are a graded scope ladder with durability tied to reversibility, each request explains what, why, and how to revoke, and revocation is as easy as granting. See AI-CO6.
- The system is stoppable and resumable without losing work, rollback states what it keeps and loses, and the autonomy boundary can move with user tenure. See AI-CO8.
- Escalation is limited to subjective trade-offs, ambiguities the system cannot resolve, and actions with lasting consequences. See AI-CO7.
- A manual override exists wherever the system tunes itself. See AI-CO13.

### 6.4 Error and recovery

- The deliverable plans verification affordances for failures that do not look like failures, and does not rely on error states the system cannot raise. See AI-ER1.
- Failure messages state the scope of the failure rather than leaving the user to assume it is global. See AI-ER2.
- Recovery preserves the request, the prior turns, and the partial output as a foundation to build on, rather than attempting to restore a state that never existed. See AI-ER3.
- No recovery action is a memory item. The correct move is recognizable on the surface that reports the failure. See AI-ER5.
- The system does not act silently. Autonomous actions disclose their own state where the accountable person is looking. See AI-ER7.

### 6.5 Feedback

- A judgment control sits at the point of the output, and either shows what the judgment did or states where it goes. A control that changes nothing is a Blocking finding under the AI refuse list. See AI-FB1.
- Where the product proposes, accepts, or ranks, the user's accept and discard decisions visibly steer the next round. See AI-FB3.
- Proactive help carries rejection memory per suggestion and per context. See AI-FB4.

### 6.6 The AI refuse list

Walk every item in the refuse list at the end of references/ai-products.md. Each occurrence is Blocking with no acceptance path.

---

## Walk 7. Task walks

Two walks, both narrated step by step. Record what the user sees, what they must decide, and what could go wrong at each step.

### 7.1 The primary flow

Take the highest-frequency task named in B1 and walk it from entry to exit under the conditions in B2: that device, that network, that expertise, that attention state, that frequency. At each step record the decision the user must make, the information available to make it, and the cost of getting it wrong.

Findings to look for: a decision made with information that is not on screen; a step that exists for the system rather than for the user; a state the design never drew; a control whose consequence is not visible before it is pressed; a path that cannot be resumed after an interruption.

### 7.2 The worst-moment scenario

Take the answer to the worst-moment tone probe at Topic 6.3 in references/interview.md, meaning the worst news this product ever delivers and how it should sound at that moment. Walk that moment as a scenario.

Check four things:

1. **The register holds.** The type, color, motion, and copy stay adequate when the content is bad. Cheerful register on the worst screen reads as dismissal.
2. **The layout holds.** The worst content fits: the longest error, the largest negative number, the fullest list of problems, the empty result where the user expected a good one.
3. **The route out exists.** The user can reach a person, undo, retry, export, or leave, and the route is on that screen rather than in a settings tree.
4. **The register that wins is recorded.** Where the worst moment contradicts the aspirational adjectives in B6, the worst moment wins and the System spec states which decisions came from it.

A design validated only at its best moment has been validated at the moment that was never at risk.

---

## Walk 8. State completeness

Every view that can display data has five states: empty, loading, partial, error, and ideal. The full rule for each lives in references/foundations.md section 11. This walk confirms they exist.

For each significant view, mark all five present or absent, and confirm three things the table in foundations calls out:

- Empty is split into first-run empty, which teaches and offers the first action, and filtered-to-nothing, which names the filter that excluded the results and offers to clear it. One state covering both is a finding.
- Partial is drawn, and no partial result is presented as though it were complete.
- Error distinguishes recoverable from terminal.

Add overflow and permission-denied where the brief calls for them: a long name, a translated string longer than the source, a list far beyond the anticipated length, and an authenticated user without authorization.

A deliverable specifying only the ideal state is incomplete. That is one finding per view, not one finding overall.

---

## Finding format

Every finding uses this shape. It matches the Critique report contract in core/workflow.md: the tell or flaw, the severity, and the fix applied or the acceptance reason, plus the trace that makes the finding auditable.

```
F<n> | <severity> | Walk <n> | <catalog ID, entry ID, or SC number, where one applies>
Flaw:     <one observable sentence: what is wrong and where a reader would see it>
Where:    <surface, component, token, or document section>
Trace:    <the B-ID this decision should have come from, or "none: undeclared default">
Fix:      <what changed>
```

Where the finding ships unfixed, replace the Fix line:

```
Accepted: <why it ships as it is, what residual cost the product carries, and who accepted it>
```

Rules for the format:

- One finding per flaw. A finding covering three surfaces is three findings.
- The Flaw line is observable. "The palette feels generic" is not a finding; "AG-C1: the accent gradient traces to no fact in B5 and no convention in B3" is.
- The Trace line is mandatory. When the answer is "none: undeclared default", the finding stands whether or not the value itself is defensible, because an undeclared default is the flaw.
- Cite by ID wherever an ID exists: AG- for tells in references/anti-generic.md, AI- for entries in references/ai-products.md, SC numbers for accessibility, U numbers for Walk 3, and the playbook rule name for Walk 4.
- An accepted finding names a person or a role. An acceptance with no owner is a finding that was ignored in a longer sentence.

## Severity scale

| Severity | Definition | Acceptance available |
| --- | --- | --- |
| **Blocking** | Fails an accessibility constant, breaches a refuse list, fabricates content, or creates a legal or safety exposure | No |
| **Major** | Defeats the engagement or the primary task: an untraced decision in the B7 area of distinction, a failed sameness test, a missing deviation mitigation, a broken primary flow, an absent required state on a primary view | Only with a named owner and a stated residual cost |
| **Minor** | Costs quality without defeating the task: an undeclared default outside the distinction area, an inconsistency, a secondary state gap, a tell with a partial escape applied | Yes, with a one-line reason |
| **Note** | An observation carried for the next iteration, or an item that depends on an open question in B11 | Not applicable; no action required |

Severity is assigned from consequence, not from effort. A one-character fix to a contrast ratio is Blocking. A large rework of a secondary surface may be Minor.

## Pass rule

The deliverable passes the gate when all five hold:

1. **Blocking findings: zero.** No acceptance path exists for any of them.
2. **Open Major findings: zero.** Each is either fixed or converted to an accepted finding carrying a named owner, the residual cost, and a B-ID trace.
3. **The untraced count from Walk 1: zero.** Every decision traces to a B-ID or is a declared default meeting the four conditions in references/anti-generic.md.
4. **The sameness test passes.** At least three decisions become wrong under the competitor swap, and those three trace to B-IDs.
5. **Every required state exists** on every primary view, per Walk 8.

Minor findings may remain as accepted findings with a one-line reason each. Notes always remain. A gate run that could not obtain one of the three inputs reports which one was missing and does not report a pass.

## The Critique report

The report is the artifact the gate produces, named in the core/workflow.md output contracts for every engagement type. Fixed shape:

```
# Critique report: <product> / <deliverable>

## Inputs
- Deliverable: <what was reviewed>
- Design Brief: <full or compressed; date>
- References loaded: <anti-generic, playbook name, foundations, ai-products where applicable>

## Result
- Verdict: PASS or FAIL
- Blocking: <n>   Major open: <n>   Minor accepted: <n>   Notes: <n>
- Untraced decisions: <n>
- Sameness test: pass or fail, with the three decisions that change under the swap

## Findings
<findings in severity order, highest first, in the format above>

## Accepted findings
<each with its reason, residual cost, and owner>

## Carried forward
<items depending on B11 open questions, with the decision each would change>
```

Order findings by severity, then by walk. For review-only engagements, severity order is the deliverable, so it carries the weight of the whole report.

## Review-only engagements

When the review-only contract routes an engagement here first, the sequence changes:

1. **Ingest before judging.** Run the ingestion protocol in references/interview.md and write the compressed Design Brief: B1 to B11 at one line each, from the material plus at most one question round. Judging a product against a brief you did not write produces preference, not critique.
2. **Mark what the brief could not establish.** Anything the material did not answer goes into B10 as a labeled assumption or B11 as an open question, and every finding that depends on it says so.
3. **Load the playbook as criteria.** Per references/domains.md, a review with no design deliverable still loads the matched playbook, and its cautions, refuse list, and accessibility floor become the criteria for this report.
4. **Run all eight walks.** Walks 4, 5, 7, and 8 apply unchanged to a shipped product. Walk 1 becomes an inference audit: name what each decision appears to have come from, and mark the decisions that appear to trace to nothing.
5. **Rank by severity and stop.** A review-only engagement reports findings and their fixes; it does not produce a redesign. Where a finding needs a design answer, state the rule that answers it and the B-ID that constrains it, and leave the execution to the engagement that follows.

Two cautions specific to reviewing someone else's work:

- **Equity is invisible from outside.** A pattern that looks wrong may be the pattern the users learned, per AG-R4 in references/anti-generic.md. Where B4 is thin, mark the finding as dependent on equity evidence rather than asserting a regression.
- **Say what already works.** A report listing only faults gives the reader no way to tell which parts survive the fixes. Name the decisions that hold and the B-IDs behind them, so the next engagement keeps them.
