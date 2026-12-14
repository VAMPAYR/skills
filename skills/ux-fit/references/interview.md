# Interview reference

Extraction protocol, probe bank, and depth rules for the ux-fit Fit Interview.

Load this file when Step 0 has material to extract, when Step 1 needs more than the nine core topics in core/workflow.md, or when an answer needs a deeper probe. The canonical workflow holds the nine topics and the two-round limit. This file holds the extraction protocol, the full probe bank under the same numbering, the assumption format, and the stop condition.

The product of this file is the input to Step 2: enough material to write B1 through B11.

## Probe format

Each probe carries three parts.

- Label: the decision input the probe collects.
- Ask: one natural phrasing. Adapt the wording to the owner and keep the input.
- Follow up when: the answer pattern that earns the deeper probe. No trigger, no follow-up.

Ask direct questions. One question asks for one decision input. A second clause is allowed only when it narrows the same input.

## Step 0. Ingestion protocol

Extract before asking. Each fact extracted removes a question from the interview. Each extraction below names the topic it answers, so the remaining topics define the interview.

### From a repository

| Extract | Where it lives | Answers |
| --- | --- | --- |
| Stack, framework, rendering model, supported browsers | package manifest, build and browser configuration | 5 |
| Existing tokens: type scale, palette, spacing base, radius scale, breakpoints | theme files, custom properties, utility configuration, variable files | 4, 5 |
| Component inventory with a usage count per component | component directory plus a usage search per name | 4 |
| Navigation structure and object model | route definitions, menu configuration, layout files | 1, 4 |
| Brand signals: logo assets, font files and licence terms, image treatment | asset directories, font loading code, marketing copy in the repository | 5, 6 |
| Accessibility state: linting rules, ARIA usage, focus management, skip links, reduced-motion queries, conformance documents | source and configuration | 5 |
| Vocabulary and supported languages | string catalogues, localization files | 2, 6 |
| States already built, including empty, loading, error, and permission-denied | component stories, tests, state enumerations | 1, 3 |
| Surfaces under pressure: the files changed most often | version control history | 8 |

Read the configuration rather than asking about it. Never infer the accessibility mandate, the brand approval chain, or the regulatory position from a repository; those are Topic 3 and Topic 5 questions.

### From a live product or screenshots

| Extract | Method | Answers |
| --- | --- | --- |
| Screen and state inventory, with the missing states named | walk every reachable surface; record which of empty, loading, error, and permission-denied exist | 1, 3 |
| Real type sizes and target sizes, smallest first | measure rendered pixels; do not estimate from an image | 2, 5 |
| Contrast reality for body text, secondary text, controls, and state colors | sample the rendered pixels and compute each ratio | 5 |
| Click depth from entry to the primary job | count steps on the shortest path | 1, 2 |
| Convention conformance and departures | compare against the conventions of the category | 7 |
| Current register: type weight, color temperature, radius, motion, copy tone | read the surface as evidence of the register it already carries | 6 |
| Persistence behavior | start a task, navigate away, return, and record what survived | 2, 3 |

### From analytics and support complaints

| Extract | Where it lives | Answers |
| --- | --- | --- |
| Device mix, viewport mix, session length, return frequency, entry surface | product analytics | 2 |
| Steps with the largest drop, ranked by volume times drop rate | funnel reports | 8 |
| Terms people search for inside the product | internal search logs | 1, 7 |
| Validation and error event counts by field | event logs | 3 |
| Repeated support questions | ticket subjects and macros | 8 |

Cluster complaints into design implications rather than into topics. Working cluster set:

| Cluster | Signal in the user's words | Design implication |
| --- | --- | --- |
| Findability | cannot find it, did not know it existed | navigation model, labeling, search, disclosure depth |
| Comprehension | did not know what that meant, wrong number, wrong units | labels, units in headers, state feedback, empty-state copy |
| Trust | charged more than expected, it changed something without saying | cost and consequence disclosure before commitment, activity log |
| Effort | had to type it twice, too many steps, lost the work | redundant entry, state persistence, saved views, defaults |
| Speed | slow, spinning, waiting | performance budget as a design requirement, progress and cancel |
| Reliability | it broke, it lost the data | error states per component, recovery path in the product |
| Recovery | could not undo it, had to call support | undo design, reversal window, self-service correction |

Record per cluster: the count, one paraphrased example, the surface it lands on, and the design implication. Bring the clusters to the interview as findings to confirm, not as questions.

### From brand assets

| Extract | Answers |
| --- | --- |
| Type families, licensed weights, and the licence limits on interface use | 5 |
| Specified palette, plus the measured contrast of every pair the interface needs | 5, 6 |
| Logo clear space and minimum size, which set header height and the smallest layout | 5 |
| Photography and illustration rules | 6 |
| Voice guidance and the words the brand avoids | 6 |

Brand guidance rarely covers interface states, density, motion, or error tone. Name those gaps as design latitude in B5 rather than inventing brand rules. When the specified palette fails contrast for a pairing the interface needs, raise it before Step 4 and record the change as a constraint conflict in B5.

### Ingestion output

Produce one inventory before any question: each fact, its source, the topic it answers, and its status of confirmed or inferred. Confirm inferences in a single line each, batched:

```
Inferred from <source>: <statement>. Correct this if wrong.
```

Then interview only the topics the inventory left open.

## Probe bank

Topic numbering matches core/workflow.md Step 1. Every topic states the design decisions it feeds, so an unanswered topic names the decisions that are blocked.

### Topic 1. Product and job

Goal: what the product does and the job users hire it to do, in the words of a user rather than the words of the company.

Design decisions this changes: the primary object on the main surface, the default screen after entry, which single action carries primary visual weight, the navigation model, and what the empty state must teach.

Probes:

- 1.1 Job in the user's words
  - Ask: "Complete this sentence the way a user would: they open this product when they need to ..."
  - Follow up when: the answer names a feature instead of a situation.
- 1.2 Trigger and handoff
  - Ask: "What happens right before someone opens this, and where do they arrive from?"
  - Follow up when: the trigger is another tool or a message from a person, which implies a handoff surface and an inbound state.
- 1.3 The one screen
  - Ask: "If the product could show one screen and nothing else, which screen keeps it useful?"
  - Follow up when: the owner names two. Two answers mark two jobs, and the design either picks a primary or splits the surface.
- 1.4 Success moment
  - Ask: "Describe the moment a user knows the product worked."
  - Follow up when: the moment happens outside the product, which calls for a confirmation and a durable record rather than an in-product celebration.
- 1.5 Declared non-goal
  - Ask: "Name a job people will try to do here that the product will decline."
  - Follow up when: the answer is empty. Ask once more; a product with no stated non-goal produces an unbounded navigation model.
- 1.6 Object vocabulary
  - Ask: "Name the things a user creates, opens, or acts on, and say which one they name out loud."
  - Follow up when: the spoken vocabulary differs from the interface labels.

Infer instead of ask when: routes, data models, and a README state the object model and the primary job. Infer both and confirm in one line.

### Topic 2. Users

Goal: expertise, context of use, devices, frequency, and the range across segments.

Design decisions this changes: density and default row height, disclosure depth, target size and pointer assumptions, the balance between learnability aids and efficiency aids, the type size floor and reading distance, and terminology.

Probes:

- 2.1 Expertise curve
  - Ask: "Describe a typical user on day one and after three months: what do they know about the work, and what do they know about this product?"
  - Follow up when: the two curves differ, for example a subject expert who is a product novice. That combination calls for expert vocabulary with product-level guidance.
- 2.2 Context of use
  - Ask: "Describe the room, the noise, the interruptions, and what else the user is doing at the same time."
  - Follow up when: interruption or occupied hands appear. Both change state persistence and target size.
- 2.3 Device and posture
  - Ask: "Which devices, held or mounted, personal or shared, and at what distance from the eye?"
  - Follow up when: shared devices appear. Identity, session handling, and on-screen privacy all change.
- 2.4 Frequency and session shape
  - Ask: "How often does a user come back, and how long is one sitting?"
  - Follow up when: returns are daily and sessions are short. Efficiency, restored state, and shortcut discovery outrank onboarding.
- 2.5 Edge segment that still matters
  - Ask: "Who is the least typical user who still matters, and what breaks for them?"
  - Follow up when: an administrator, an auditor, an approver, or an assisted user appears. Those roles are usually undesigned.
- 2.6 Assistive technology and conditions
  - Ask: "Which users work with a screen reader, magnification, switch access, gloves, or in poor lighting?"
  - Follow up when: the answer is uncertain. Treat the answer as unknown and hold the accessibility floor without exception.

Infer instead of ask when: analytics give the device mix, session length, and return rate directly. Infer those three. Never infer expertise from a device mix.

### Topic 3. Domain and cost of error

Goal: the field, the worst realistic error, its consequence, its reversibility, and who pays for it.

Design decisions this changes: confirmation friction per action class, undo design and reversal window, destructive action styling, validation timing and strictness, how much state is preserved across interruption, the alerting model, and which playbook loads at Step 5.

Probes:

- 3.1 Worst realistic error
  - Ask: "Describe the worst thing a user could do here by accident in one click, and what happens next."
  - Follow up when: the consequence reaches money, a physical action, or another person. That action class earns asymmetric friction.
- 3.2 Reversibility and window
  - Ask: "For that action, can it be undone, by whom, and for how long?"
  - Follow up when: reversal needs support intervention. Prevention then outranks recovery, and the recovery path itself becomes a design target.
- 3.3 Error direction
  - Ask: "Which is worse here: a missed signal or a false one?"
  - Follow up when: the two costs differ. The answer sets alert thresholds, default strictness, and how loudly uncertainty is shown.
- 3.4 Who pays
  - Ask: "When an error happens, who pays for it: the user, a third party, or the business?"
  - Follow up when: a third party pays. The acting user gets weak feedback and needs explicit verification before commit.
- 3.5 Governing rules
  - Ask: "Which rules govern this product: safety, privacy, financial conduct, an accessibility mandate, or platform certification?"
  - Follow up when: the owner is unsure. Record the uncertainty in B11 and design to the stricter reading.
- 3.6 Recovery today
  - Ask: "When something goes wrong today, what does a user do first?"
  - Follow up when: the answer is a phone call or a message to support. The recovery path belongs inside the product.

Infer instead of ask when: the field is visible from the repository or the public copy. Infer the field only. Reversibility, error direction, and the regulatory position are never inferred.

### Topic 4. Current alternative and equity

Goal: what users do today, and which existing parts must survive the work.

Design decisions this changes: what is kept unchanged, transition and migration design, which conventions are borrowed from the current tool, the scope boundary of a redesign, and what the critique is allowed to call broken.

Probes:

- 4.1 The current path
  - Ask: "Walk through how this job gets done today, step by step, including the spreadsheet and the paper."
  - Follow up when: an external artifact appears. A spreadsheet, a notebook, or a message thread names a gap the product has not filled.
- 4.2 Load-bearing habits
  - Ask: "Which parts of the current product do users rely on, name in conversation, or complain about the moment they change?"
  - Follow up when: the owner names a screen. Ask which behavior on that screen carries the reliance.
- 4.3 Muscle memory
  - Ask: "Which actions do users perform without looking?"
  - Follow up when: any exist. Their position and shortcut are fixed and sit outside the scope of change.
- 4.4 Failed changes
  - Ask: "Which past change was reverted or resisted, and what was the reason given?"
  - Follow up when: an answer exists. A rejected change marks the equity boundary more precisely than any other probe.
- 4.5 Switching cost
  - Ask: "What would make a user go back to the old way?"
  - Follow up when: the answer names speed or a missing shortcut. Performance and keyboard parity become design requirements, not engineering details.

Infer instead of ask when: prior design work, a component library, and live screens are equity evidence. Treat a heavily reused component as load-bearing until an answer contradicts it.

### Topic 5. Hard constraints

Goal: what cannot change: brand rules, stack, accessibility mandate, compliance, platform, performance, and delivery.

Design decisions this changes: type family and licensing, color latitude, which components can exist, the motion budget, image weight and font loading, supported breakpoints, and whether a redesign is permitted at all.

Probes:

- 5.1 Brand rules with force
  - Ask: "Which brand elements are fixed by someone outside this team: logo, color, type, voice?"
  - Follow up when: the owner calls brand flexible. Ask who signs off; an unnamed approver becomes a late constraint.
- 5.2 Stack and component reality
  - Ask: "Which component library, framework, and tokens exist today, and what does adding one new component cost?"
  - Follow up when: a library exists. Direction must be expressed inside it, or the cost of leaving it must be named in the deliverable.
- 5.3 Accessibility mandate
  - Ask: "Which conformance level is contractually required, and who verifies it?"
  - Follow up when: nobody verifies. The design carries the floor regardless, and B11 records the verification gap.
- 5.4 Performance and network
  - Ask: "What is the slowest device and the worst network this product must serve?"
  - Follow up when: low-end devices or mobile networks appear. Image strategy, font loading, and the motion budget follow from that answer.
- 5.5 Platform and distribution
  - Ask: "Which platforms ship this, and which review or certification gates apply?"
  - Follow up when: a store review or a certification gate exists. Its interface requirements are constraints, not suggestions.
- 5.6 Deadline and builder
  - Ask: "When does this ship, and who builds it?"
  - Follow up when: the timeline forbids a system rebuild. Scope the direction to a delta and say so in B9.

Infer instead of ask when: the repository states the stack, the library, the breakpoints, and the current tokens. Read them. The accessibility mandate and the brand approval chain are always asked.

### Topic 6. Emotional register

Goal: three adjectives the product should evoke and three it must never evoke, each translated into a decision.

Design decisions this changes: type family and weight, radius scale, color saturation and temperature, motion duration and easing, copy tone, density and whitespace, and the illustration policy.

Probes:

- 6.1 Three and three
  - Ask: "Name three adjectives this product should evoke, and three it must never evoke."
  - Follow up when: the adjectives are generic, such as clean, modern, or simple. Ask which existing product already feels that way and what specifically produces the feeling.
- 6.2 The anti-example
  - Ask: "Name a product in any category whose feel would be wrong here, and say what is wrong about it."
  - Follow up when: always. Anti-examples produce sharper constraints than aspirations.
- 6.3 Worst-moment tone
  - Ask: "What is the worst news this product ever delivers, and how should it sound at that moment?"
  - Follow up when: the register for the worst moment contradicts the aspirational adjectives. The worst moment wins, and the adjectives are revised.
- 6.4 Voice owner
  - Ask: "Whose voice is this: the company, a colleague, an instrument, or a guide?"
  - Follow up when: the answer is a person-like voice. Set the anthropomorphism boundary before Step 4, and again at Step 6 when the product includes AI behavior.
- 6.5 Vocabulary
  - Ask: "Which words does this audience use for the core objects, and which words are wrong here?"
  - Follow up when: interface labels differ from the spoken vocabulary. Relabeling is the cheapest high-value change available.

Infer instead of ask when: brand assets carry register signals in type weight, color temperature, photography, and copy rhythm. Infer the current register from the assets and ask only about the target.

### Topic 7. Distinction

Goal: the competitive set and the difference the design must make visible.

Design decisions this changes: what the first screen leads with, where the design departs from category convention and where it conforms, the one memorable element, and the candidate directions at Step 3.

Probes:

- 7.1 The set
  - Ask: "Which three products does a buyer compare this against, and which one do they usually pick?"
  - Follow up when: an incumbent is named. Study its conventions before departing from them.
- 7.2 The visible difference
  - Ask: "What is true about this product that a competitor cannot claim, and how would a user see it in the interface within ten seconds?"
  - Follow up when: the difference is invisible in the interface. Making it visible becomes the design work at Step 3.
- 7.3 Convention audit
  - Ask: "Which category conventions must be kept because users depend on them?"
  - Follow up when: the owner wants distinction everywhere. Distinction spends attention; spending it on navigation costs comprehension.
- 7.4 The one memory
  - Ask: "If a user remembers one visual thing an hour after closing the product, what should it be?"
  - Follow up when: the answer is a color alone. Push toward a structure, a motion, or a recurring element that carries meaning.
- 7.5 Sameness risk
  - Ask: "With the logo removed, which competitor would this design be mistaken for?"
  - Follow up when: any name is given. That is the direction to move away from at Step 3.

Infer instead of ask when: public copy and competitor surfaces give the set and the claimed difference. Infer the set. Confirm the difference, because the claimed difference and the real one often diverge.

### Topic 8. Evidence

Goal: what is known from data rather than from opinion.

Design decisions this changes: which problems are prioritized, the severity ranking in the Critique report, whether a claim ships as fact or as expectation, and where instrumentation must be added.

Probes:

- 8.1 Complaint clusters
  - Ask: "What do users complain about most, in their own words, over the last quarter?"
  - Follow up when: complaints concentrate on one flow. That flow leads the scope.
- 8.2 Drop-off
  - Ask: "Where do users stop, and at which exact step?"
  - Follow up when: one step holds a sharp drop. Ask what the step requires of the user, then treat it as the primary target.
- 8.3 Support load
  - Ask: "Which questions does support answer over and over?"
  - Follow up when: a repeated question maps to a label, a state, or a missing confirmation. Those are cheap fixes with an observable effect.
- 8.4 Observed sessions
  - Ask: "Has anyone watched a user work, and what surprised the observer?"
  - Follow up when: a surprise exists. Surprises mark the gap between the team's model and the user's model.
- 8.5 Instrumentation gap
  - Ask: "Which decision cannot be settled with the data available today?"
  - Follow up when: the missing measure is cheap to add. Name it in the deliverable as an instrumentation requirement rather than guessing.

Infer instead of ask when: analytics exports, review text, and tickets are readable directly. Cluster them first and present the clusters for confirmation.

### Topic 9. Success and scope

Goal: the outcome that defines success and the engagement type.

Design decisions this changes: which artifacts ship, the depth of the System spec, whether several directions are explored or one is refined, and what the Critique report measures against.

Probes:

- 9.1 The outcome
  - Ask: "What has to be true in three months for this work to have been worth doing?"
  - Follow up when: the answer is an output such as a new design. Ask what changes for a user or for the business.
- 9.2 The measure
  - Ask: "Which number moves, and who watches it?"
  - Follow up when: no number exists. Agree on one observable proxy and record it in B9.
- 9.3 Engagement type
  - Ask: "Is this a new product, a redesign, an improve pass on what exists, a review, or one flow?"
  - Follow up when: the answer is a redesign on a short timeline. Scope to a delta and state the boundary. Improve fits when the product must stay recognizably itself and only the necessary things change; an owner who wants a different direction wants a redesign.
- 9.4 Decision rights
  - Ask: "Who approves the direction, and what would make them reject it?"
  - Follow up when: an approver sits outside the conversation. Their constraints belong in B5 before Step 3, not after the direction is chosen.
- 9.5 Out of scope
  - Ask: "Which parts of the product are not being touched?"
  - Follow up when: the boundary is unclear. An unbounded scope produces a System spec nobody can apply.

Infer instead of ask when: the request phrasing names the engagement type. Infer it and confirm in one line. Decision rights are never inferred.

## Assumption protocol

Every unconfirmed inference is labeled, carried into B10, and cited wherever it does work.

Format in B10:

```
A<n> (<topic or B-ID>): <the assumption>. Basis: <derived | stated | default>. Impact if wrong: <what changes>.
```

Basis values:

- derived: taken from ingested material.
- stated: given by a stakeholder without authority to confirm it.
- default: a convention applied for lack of information.

Rules:

- A decision that rests on an assumption names it at the decision itself, next to the B-ID trace. A listing in B10 alone is insufficient.
- An assumption with no impact statement is not an assumption; drop it or ask.
- When two assumptions conflict, resolve them before Step 3 or record both with the decision each would change.

Correction invitation, delivered with the artifacts:

```
These decisions rest on assumptions A1 to A<n>, listed in B10 with the decision each carries.
Correct any line. The brief updates first, then every decision that traces to it.
```

## Anti-interrogation rules

- Two rounds maximum, six questions maximum per round. Unused budget is not spent for completeness.
- Batch by value. Rank open topics by the number of downstream decisions they block. Default first round for a design engagement: Topic 3, Topic 2, Topic 5, Topic 1, Topic 6, Topic 9. Default second round: Topic 7, Topic 4, Topic 8, plus the follow-ups the first round triggered.
- For a redesign, Topic 4 moves into the first round. For review-only, run one round weighted to Topic 3, Topic 2, Topic 5, and Topic 9.
- Never re-ask what the material already answered. State the inference and invite a correction; a confirmation line costs the owner seconds, a question costs minutes.
- Prefer a confirmable statement over an open question wherever a plausible inference exists.
- When an answer is vague, do not repeat the question. Ask for the last concrete instance instead.
- Do not ask for figures nobody holds in memory. Ask where the figure lives.
- When the owner says to just decide, stop asking. Proceed on labeled assumptions, deliver, and put the open items in B11. Do not reopen the interview during delivery.
- Ask nothing whose answer would change no decision.

## Stop condition

The interview ends when B1 through B11 can each be written with a source: an answer, an ingested fact, or a labeled assumption.

- Test the brief before asking another question. A B-ID with content and a source is done.
- Unresolved items move to B11, each with the decision it would change. An item earns a place in B11 only when its resolution would change a design decision; everything else is dropped.
- After the brief is written the interview is closed. A later question is allowed only when a specific decision cannot be made, and it is asked with that decision stated in the same line.
