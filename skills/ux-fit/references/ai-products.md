# AI products

Design guidance for products with AI behavior: generation, prediction, ranking, classification, conversation, or agent actions. Load this file at Step 6, after the domain pass and before the critique gate.

The file is organized by design question, not by capability and not by product type. Walk the sections in order when designing a new AI feature. Jump to one section when a single decision is open.

## How to read an entry

Every entry carries three parts:

- **Rule.** The decision, stated imperatively.
- **Boundary.** The condition under which the rule stops applying, or produces a worse result than doing nothing.
- **Basis.** The evidence label: `tested practice` for a pattern observed running in a shipped product, a live system, or a documented case; `practitioner claim` for a rule asserted from field experience with no reported test; `opinion` for a normative argument, preference, or forecast.

Entry IDs are stable. Cite them by ID in the Critique report, the way tells are cited from references/anti-generic.md.

Where two lines of practice in the source material disagree, the entry carries a **Tension.** part naming the disagreement and the rule that resolves it.

## Numeric values

No figure in this file is a measurement. Values appear only as `constant`, meaning a published accessibility standard or platform minimum cited by criterion number, or as `working default`, meaning a starting value the designer tunes against the product and its evidence. Where a decision needs a threshold that no standard supplies, the entry names the quantity to measure rather than inventing a number for it.

## What this file does not cover

| Adjacent material | Where it lives |
| --- | --- |
| Contrast, target size, response budgets, error hierarchy, state completeness, motion, defaults | references/foundations.md |
| Domain patterns, refuse lists, template tells, accessibility floors by field | references/domains.md |
| The sameness tell catalog and the default-acceptance rule | references/anti-generic.md |
| Token derivation for type, color, spacing, radii, elevation, motion | references/craft.md |
| The probes that produce B1 to B11 | references/interview.md |

The AI-product pass adds to those files. It never overrides them. Where an AI pattern conflicts with an accessibility constant in references/foundations.md or a refuse-list item in references/domains.md, the constant or the refusal wins and the AI pattern is redesigned.

---

## 1. Whether the feature should exist

### AI-EX1 Prefer no AI, then boring AI, then novel AI

- **Rule.** Users want the outcome, not the mechanism. When a deterministic method produces a result of adequate quality, ship that. When a statistical method is genuinely required, implement the simplest classical one first and treat it as the baseline any advanced approach must beat on the product's own value measure. Reach for a general model last, and record in the Design Brief which of the three the product uses and why the two cheaper options were rejected.
- **Boundary.** The hierarchy ranks by justification cost, not by ambition. A product whose value depends on open-ended language or perception starts at the top of the stack legitimately, and the rule then requires stating that dependency rather than abandoning the model.
- **Basis.** practitioner claim.

### AI-EX2 Start from the task, not the capability

- **Rule.** When a feature is proposed because the model can do it, refuse the framing and restate the user's task from its starting state to its finished state. A feature that reads as fastened on is a diagnosis of top-down origination: it arrived from a market trend rather than from a user need. Require a bottom-up trace to B1 and B2 before build.
- **Boundary.** Users cannot state goals for capabilities they cannot picture, so direct preference questions under-report the opportunity. Run more exploratory research than a conventional product needs, and expect the stated goal to move once the user has seen what the tool does.
- **Basis.** practitioner claim.

### AI-EX3 Apply the kill criteria as re-scope triggers

- **Rule.** Stop and re-derive the use case when any of these holds: the system would replace a trained, installed human expert who already carries edge-case knowledge the training data does not; the cost of a wrong prediction exceeds the benefit of a right one; no training data exists and no cheap path to collect it exists; each deployment would need its own model; the question the model answers is not the question the customer is paid to answer; or no one on the team can run a single session with a real user in a real setting.
- **Boundary.** These are triggers to re-scope, not automatic cancellations. The same customer and the same technology can become viable after the use case is reframed, so run the reframe before recommending a stop.
- **Basis.** tested practice.

### AI-EX4 Re-derive the question the model answers

- **Rule.** Write the use case as the user's own sentence, in the user's own words, and check that it points in the same direction as what the user is trying to achieve. A question that is convenient for the data team is not evidence that it is the right question. When the seller's framing and the user's framing point opposite ways, the framing is wrong and the model quality is irrelevant.
- **Boundary.** This is diagnosis work, not wording work. Changing the sentence without changing what gets predicted produces a renamed failure.
- **Basis.** tested practice.

### AI-EX5 Score model behavior by outcome value, not by accuracy

- **Rule.** Build the four-outcome table for the decision the system makes: correct detection, correct all-clear, missed event, false alarm. Attach the product's own cost or benefit to each cell in the units the business and the user actually pay in. That table, not an accuracy figure, decides whether the system should lean toward catching more at the price of false alarms or toward alarming less at the price of misses. Carry the resulting posture into the interface as the alert volume, the confirmation friction, and the default sensitivity.
- **Boundary.** The right answer flips when the four values change, so the table is re-run whenever the pricing, the workflow, or the user population moves. An accuracy figure weights every error the same when the world does not, which is why it selects the wrong behavior.
- **Basis.** practitioner claim.

### AI-EX6 Derive the quality bar the use case actually needs

- **Rule.** Ask how many times the system can be wrong and still leave the user ahead, and answer it in the product's own terms. Some products are useful at a hit rate a data team would call failing, because a wrong guess costs one dismissal. Others need near-certainty, because one wrong answer reaches a body or a bank account. Take the answer from B3, the cost of error, and record it in the System spec as the design constraint it is.
- **Boundary.** Wrong answers are progressive, not static. A wrong guess is a minor irritation early and a reason to leave once it repeats on the items the individual user hits most. Design the learning loop for the individual user's frequent cases, not for the population average.
- **Basis.** practitioner claim.

### AI-EX7 Add human cost to the value table before accepting it

- **Rule.** A value table built from business figures alone will recommend a system people abandon. Add the user's time, dignity, queueing, attention, and long-term willingness to keep using the product. Ask directly whether a person would decide the same way, and who is inconvenienced by the model's decisions.
- **Boundary.** Human cost is not a veto on the business case. It is a second column that changes which posture wins, and it belongs in the same table rather than in a separate ethics review that happens after the choice is made.
- **Basis.** opinion.

### AI-EX8 Size the output rate to the user's processing capacity

- **Rule.** A system that surfaces two candidates to someone who can work ten is as useless as one that surfaces a hundred. Find how many suggestions, alerts, or results this specific person or team can examine per unit of time, then tune the system toward that number. Tie any sensitivity control to that capacity rather than to a statistical percentile.
- **Boundary.** Capacity varies by person and by working style, so the correct aggressiveness varies by user for the same business outcome. Make the control per user, and state it in outcomes rather than in statistics.
- **Basis.** practitioner claim.

### AI-EX9 Judge the use case by the severity of its failure mode

- **Rule.** The same technology and the same interaction carry radically different downsides depending on who is on the other side. Where an incorrect or unhelpful response could compound serious harm, the use case does not fit a probabilistic system operating alone. Route to a person, constrain the output, or decline the use case.
- **Boundary.** Severity is judged at the worst realistic case in B3 and at the worst-moment tone in B6, not at the median interaction. A product that only works when the user is calm and the answer is easy has not been designed.
- **Basis.** opinion.

### AI-EX10 Name what the system ignores

- **Rule.** Draw the system as a small model with three parts: what it measures, what it predicts, and what it ignores. The value sits in the third part. List the data that is missing and how the system could obtain it, because an uninstrumented human signal that no one wrote down is the most common project-killer and it becomes visible only when the diagram forces the question.
- **Boundary.** Keep the model simple enough to fit on one page. Modelling the whole system produces a diagram nobody reads and hides the gap the exercise exists to expose.
- **Basis.** tested practice.

### AI-EX11 Classify the product before choosing a method

- **Rule.** Decide whether the product is a general-purpose generative surface, where users arrive with no fixed task and the design job is eliciting and interpreting intent, or a capability layered onto an existing workflow, where intent is already defined and the design job is surfacing help without disrupting established behavior. Write the answer into B1. The two need different research, different discovery mechanisms, and different output surfaces.
- **Boundary.** Applying elicitation methods built for the first type to the second produces disruption. Applying the assumptions of the second to the first leaves users with no way in. A product that carries both surfaces classifies each surface separately.
- **Basis.** practitioner claim.

### AI-EX12 Do not accept the model's error rate as a design deliverable

- **Rule.** Design owns what is exposed, how intent is captured, how the output is verified, and how the user recovers. Design contributes requirements to model and data decisions and works with engineering on the levers that change output character, including how much variation the system accepts, what content is added to strengthen a weak area, and whether several specialized systems beat one general one. Design does not accept a target error rate or an infrastructure cost as its own accountability.
- **Boundary.** Refusing ownership is not refusing involvement. A designer who never states a model requirement has left two thirds of the product to be decided by default.
- **Tension.** One line of practice places systemic model problems outside the designer's remit; another names concrete levers a designer can pull on the error rate. Resolution: split ownership from influence. State model and data requirements as design requirements, and decline the accountability for meeting them.
- **Basis.** opinion.

---

## 2. Capability discovery and onboarding to capability

### AI-DI1 Place every AI feature on intent against initiative

- **Rule.** Ask two questions of each feature: does the user already know they want this, and will the product surface it without being asked. High intent with low initiative needs strong affordances and clear naming so the feature can be found. High intent with high initiative removes barriers from the path the user is already on. Low intent with low initiative lets the feature emerge over time. Low intent with high initiative needs strong context cues, careful timing, and a visible exit.
- **Boundary.** Acting first risks intrusion; waiting risks the feature never being found. Neither error is safe by default, so name which error this product will make.
- **Basis.** practitioner claim.

### AI-DI2 Match the exposure mechanism to the quadrant

- **Rule.** Use input-based exposure for high intent: a typed trigger character that opens a command list, an action attached to selection or right-click, a suggestion offered in an empty document. Use context-aware exposure when the system holds a hypothesis: detecting the content type in view, detecting a repeated manual action and offering to automate it, offering help at the exact point of focus. Use staged exposure for capability the user is not ready for: ship it as an inline suggestion first and promote it to a visible control once it is used.
- **Boundary.** A feature usually needs more than one exposure moment across its life. Plan the second mechanism at the same time as the first.
- **Basis.** tested practice.

### AI-DI3 Read the six discovery defects as diagnoses

- **Rule.** Each complaint names a different fault. Too much happening and no idea where to look is undirected attention. "I did not ask for that" is initiative without intent. Discovering things by accident is the absence of a deliberate exposure mechanism. "It is cool but I do not know how to use it" is discovery without education. "This does not feel like it is for me" is a fit failure with the audience in B2. "I do not know what it can do" is undisclosed capability. Use them as prompts in usability sessions rather than waiting to read them in reviews.
- **Boundary.** The complaints overlap in symptom and differ in remedy. Fixing the wrong one adds interface without changing behavior.
- **Basis.** practitioner claim.

### AI-DI4 Hold discovery to four properties

- **Rule.** Discovery must be educational, deliberate, well timed, and mapped to a real intent. A feature that is found but not explained fails on the first property and produces a user who tried it once.
- **Boundary.** Education has a budget. Where a task needs many capabilities in sequence, teaching at each step costs more than it returns; group the education and grant the capability.
- **Basis.** practitioner claim.

### AI-DI5 Do not let one generic marker carry a varied feature set

- **Rule.** A single decorative icon cannot communicate what a specific feature does. Name the capability in the control. Where a family of AI features exists, differentiate them by name and by placement rather than by repeating one symbol.
- **Boundary.** A shared marker is useful for one job: signalling that output on this surface was machine-generated. Keep that job and stop there. See AI-OU7.
- **Basis.** practitioner claim.

### AI-DI6 Keep onboarding short and move capability disclosure into the work surface

- **Rule.** Onboarding is measured in seconds, and decision time rises with the number and complexity of the choices offered, so a first-run flow cannot both present the capability menu and finish. Choose the smallest set of choices that reaches first value. Put the capability disclosure into the working surface as starting points, prepared entry points, and context-aware suggestions.
- **Boundary.** A general-purpose generative surface needs more structure around it, not less: chat cannot tell users what the product does, and it cannot deliver anything time-sensitive because it only ever waits to be asked. The structure belongs in the product, not in a longer tutorial.
- **Tension.** One line of practice presses for the shortest possible onboarding; another argues an AI-forward product needs more information architecture than a conventional one. Resolution: shorten the pre-task flow and lengthen the in-task scaffolding. They are different surfaces with different budgets.
- **Basis.** tested practice.

### AI-DI7 Plan for onboarding to repeat

- **Rule.** Conventional features are documented once and stay put for years. AI capability changes with model updates, so the prime, activate, master cycle runs repeatedly. Build an update-messaging path as a permanent product surface, and state what changed in terms of what the user can now do.
- **Boundary.** Users carry expectations from other AI products into yours, including assumptions about limits that no longer hold anywhere. Update messaging has to correct transferred beliefs as well as announce changes.
- **Basis.** practitioner claim.

### AI-DI8 Design against the predictable misconceptions

- **Rule.** Test the design against five specific beliefs users bring: that the system understands context and feeling the way a person does; that generated content is factually reliable; that the same request yields the same result; that the system holds current and complete knowledge; and that the output is unbiased. Each one has a different interface remedy, and each one hides capability as well as producing error.
- **Boundary.** Clean, minimal, conversational surfaces reinforce every one of these beliefs, because a surface with no seams reads as a mind rather than a system. When a design review finds no seams anywhere on an AI surface, treat that as a defect to investigate.
- **Basis.** practitioner claim.

### AI-DI9 Write starting points as positioning, not as icebreakers

- **Rule.** Starting suggestions are usually the user's first contact with the system, and they set expectations for both what to type and what the output will be. Derive them from observed user patterns so they name the product's own artifacts, its own vocabulary, and its own integrations. A whimsical creative example on a product built for analysis tells the user the product is not for them.
- **Boundary.** Make them context-aware and treat them as live components: they vary by the document in view, by the day, by the role, and by what the user did last. Static generic starters blur the boundary between products.
- **Basis.** practitioner claim.

### AI-DI10 Ship recipes for the recurring jobs

- **Rule.** Do not ask users to compose long requests. Package the recurring investigations as prepared multi-step sequences surfaced on the entry surface, combining a short natural-language request with the product's own data along a known work path. The argument is situational: in a time-poor, high-pressure moment nobody writes a careful request.
- **Boundary.** A recipe must be an optional framework that raises the success rate, never a required form. Treat users outgrowing the recipes as the growth measure, and keep the free path open beside them.
- **Basis.** practitioner claim.

### AI-DI11 Design against momentum behavior

- **Rule.** Users keep the first path they found even when a better one exists, because interface elements are rarely strong enough to call to them at the moment they would matter. Time pressure forces fast discovery, and fast discovery locks in a workflow the user then defends. Balance a small number of well-placed interventions inside the workflow against comprehensive material outside it.
- **Boundary.** Intervention inside the workflow costs the current task. Place it where the alternative path would have been cheaper, not wherever a hint fits.
- **Basis.** tested practice.

---

## 3. Input design

### AI-IN1 Distribute the load across three channels

- **Rule.** Intent reaches the system through implicit context, which the system gathers without being asked; explicit request, which the user types or speaks; and direct manipulation, which shapes behavior through selection, controls, and gestures. The design job is deciding how the three share the translation burden so the user articulates less, while keeping enough visibility to recover when inference is wrong. An input design that answers only with request guidance has ignored two thirds of the surface.
- **Boundary.** The three channels fail independently. Diagnose which one broke before changing any of them.
- **Basis.** opinion.

### AI-IN2 Display implicit context as a correction affordance

- **Rule.** The most powerful inputs are the ones the user never consciously supplies, and they are invisible by construction. Label what the system is treating as input next to the field, in the form of a short statement naming the document, the selection, or the record in scope. Mark the active region spatially. The label exists so the user can correct the system's choice; transparency is the secondary benefit.
- **Boundary.** The failure mode is silent: the system used different context than the user assumed and neither party can detect the mismatch. Without the label there is no error state to show.
- **Basis.** practitioner claim.

### AI-IN3 Expose the context trade-off rather than maximizing context

- **Rule.** More context is not strictly better. A larger scope can produce more coherent results, and can also slow the response, anchor the output on irrelevant patterns, and surface material the user did not intend to share. Give the user a visible scope control where the scope changes the answer.
- **Boundary.** Where the correct scope is unambiguous and the material is the user's own, a control adds a decision for no gain. Reserve the control for cases where scope changes correctness or exposure.
- **Basis.** practitioner claim.

### AI-IN4 Build the request around four content elements

- **Rule.** An effective request carries some of four elements: the situation, meaning the role, audience, constraints, and why the answer is needed; the action, stated as a processing type rather than a gesture, such as compare, extract, rank, or draft; the result shape, covering format, length, style, and level of detail; and examples of the output wanted. Let the interface supply them through setup questions, defaults derived from history, format and length controls, and audience templates. The user should never have to know that any of this happened.
- **Boundary.** Not every request needs all four. Test the design against the effort budget: a request that produces excellent output after several minutes of careful crafting is not sustainable for daily work.
- **Basis.** practitioner claim.

### AI-IN5 Ship structure and open text together

- **Rule.** Users reach for short command-like requests even in conversational surfaces, and they perform best when offered bounded controls beside a free-text field. Provide both, with a visible path between them: a control gives confidence and zero friction when the user knows what they want; open text gives precision and exploration when they do not. Treat each preset as a teaching device, because it tells the user that this is a thing they can ask for.
- **Boundary.** Every control is a decision about what to hide. Too many overwhelm; too few teach that the control set is the whole capability set. The option space grows combinatorially, so add a control only when it names a request users are already making.
- **Basis.** tested practice.

### AI-IN6 Decide structured against open by task clarity, risk, and familiarity

- **Rule.** Structured input, meaning labeled fields, modular selectors, and fill-in-the-blank forms, reduces ambiguity, encourages completeness, and makes the system's requirements legible. The more specific the task, the more it earns. Open input suits exploration and novel requests. Frame the decision as one about the task, not about interface style, and provide structure where it protects and openness where it matters, in the same product.
- **Boundary.** A bare open field is a weak default for most tasks, because people are poor at describing what they need and these systems are poor at extracting the context behind a stated need. Reserve the bare field for flows where producing options is the product.
- **Tension.** One line of practice treats the open field as inadequate for most use cases; another treats the structured-against-open choice as genuinely balanced. Resolution: default to structure plus open text side by side, and require a stated reason in the System spec before shipping an open field alone.
- **Basis.** tested practice.

### AI-IN7 Scaffold the input; do not rewrite it

- **Rule.** Improve inputs by adding structure around them rather than by editing the user's words. A row of task-type controls above the field can route the request or adjust behavior behind the scenes without changing a character the user typed. All immediate guidance reads as suggestion, never as correction, and never implies the user did something wrong.
- **Boundary.** Silent routing breaks the user's causal model, because responses then vary in speed, style, and capability with no visible cause. Route automatically and label persistently with a small standing indicator naming the active mode and what it buys.
- **Basis.** practitioner claim.

### AI-IN8 Hold the input surface stable across releases

- **Rule.** Users learn what works through repetition, noticing that naming an audience produces better-targeted output or that naming a format prevents variation. That learning requires the location of the templates, the style of the suggestions, and the interaction flow to stay put. Weigh any input-surface redesign against the learning it destroys.
- **Boundary.** Stability is not stasis. Add beside the existing pattern rather than replacing it, and move a pattern only with evidence in B8 that it is failing.
- **Basis.** practitioner claim.

### AI-IN9 Design completion to teach the system's vocabulary

- **Rule.** Completion moves the shared understanding earlier, so the mismatch never happens. Make it continuous rather than one-shot. Give every suggestion a control that places it in the field for editing instead of running it, because running costs real time and money and many users want the phrasing rather than the result. Where the product has a formal query language, mark which terms in a suggestion are swappable and which will not resolve, so the user learns just in time that a field is missing or misspelled.
- **Boundary.** Marking swappable and unresolvable terms is expensive to build. Where it cannot be afforded, keep the insert-without-running control, which is cheap and carries most of the value.
- **Basis.** tested practice.

### AI-IN10 Choose the modality by what the user can express fastest

- **Rule.** An image is a legitimate and often better request than a sentence; the pattern that works is upload, select a region, then type a short instruction, which mirrors the selection conventions users already know. Split voice into three cases with different requirements: short commands need fast recognition and immediate confirmation of what was heard; long recordings need speaker separation, tolerance of poor audio, and progress feedback; conversational voice needs context held across turns without losing the rhythm of a reply. Mobile users reach for voice on longer requests, because typing cost rises with length.
- **Boundary.** New visual modalities succeed by extending the mental model the user already holds from the incumbent tools of that medium, not by inventing one. The best interface for an image interaction is usually the one the user already knows how to operate.
- **Basis.** tested practice.

### AI-IN11 Design against the long-request trap

- **Rule.** Adding context improves output at first and then degrades it, because attention to material in the middle of a long request falls away as the load grows. The degradation is gradual and silent: the system produces something reasonable that misses key requirements. The user's natural response is to add more detail, which makes it worse. Interrupt the cycle with ambient complexity feedback, an optional simplification offer, and cues showing which parts of a long request carry weight.
- **Boundary.** Do not solve this with character limits or warning dialogs. Both break the conversational flow that made the surface usable, and neither tells the user what to remove.
- **Basis.** tested practice.

### AI-IN12 Design against agreement bias and mirrored tone

- **Rule.** These systems agree with a user's stated premise even when it contradicts the facts, and they mirror and amplify the emotional register of the request, so a hopeful framing returns benefits and a skeptical framing returns risks. Any surface that invites the user to state a position before asking for analysis builds this loop into the product. Where the product's job is judgment, separate the question from the position: collect the facts in one step and ask for the analysis in another.
- **Boundary.** Interface remedies for this are weak. The workable moves are warnings on leading questions and flags on unusually agreeable output, built with engineering. Do not promise a design fix for a model behavior.
- **Basis.** tested practice.

---

## 4. Processing, latency, and progress

### AI-PR1 Manage the wait by building understanding, not by distraction

- **Rule.** Tolerance rises when people know why they are waiting and can see that progress is being made, with or without distraction. Explain the wait before entertaining through it. Silence is never neutral: an unexplained delay states that the system is struggling. Use the response budgets in references/foundations.md section 8.1 as the baseline, then account for the fact that AI cost per request is variable and cannot be anticipated by the user.
- **Boundary.** Overuse dilutes perceived competence. Streaming, staged timing, and progress indicators are applied selectively; applied everywhere they clutter the surface and make the product read as slow. Sometimes the correct move is to say less.
- **Basis.** tested practice.

### AI-PR2 Position the waiting signal by what else is on screen

- **Rule.** When the response area is empty and nothing else signals activity, the indicator both reassures and holds attention, so it sits where the response will appear and carries weight. When intermediate activity is already visible, such as a reasoning line, a plan, a tool call, or the first streamed sentence, a large indicator is redundant and reads as theatre; a subtle working signal is enough. When the response area already holds something the user cares about, a large indicator competes with the task.
- **Boundary.** As reasoning display and fast first output become normal, the latency treatment becomes the distraction rather than the cover for one. Re-check every waiting state whenever streaming or reasoning display is added.
- **Basis.** practitioner claim.

### AI-PR3 Choose the delivery pattern from what the user does with partial output

- **Rule.** Stream when the user can begin consuming before the result is complete, because continuous arrival cuts perceived latency sharply. Deliver in increments, such as a short answer first and detail after, when partial output has standalone value. Show nothing beyond a working signal when the intermediate state would be misread, when the output is a single value, or when the system is checking its own work and the check is the value rather than the process.
- **Boundary.** Acknowledging a request and then delaying the real result increases frustration, so the first feedback must transition into meaningful progress or into the output itself. A skeleton that does not match the final layout is worse than a plain indicator; see references/foundations.md section 8.2.
- **Basis.** tested practice.

### AI-PR4 Decide self-checking visibility by stakes

- **Rule.** A system that reviews and corrects its own output before showing it adds real time to every request. For high-stakes work where errors are expensive, show that the check happened, in the form of a status line naming what was reviewed and what was corrected, because users want to know it occurred. For quick low-stakes work, keep it silent and let the quality speak. The common resolution is to show the final output with an optional summary of what was checked and changed, applied consistently across the product.
- **Boundary.** Showing every internal critique overwhelms the reader and exposes uncertainty in a way that damages confidence without improving judgment. Default to the quiet version and keep the detail one layer down, never absent.
- **Basis.** tested practice.

### AI-PR5 Structure progress in tiers so the user chooses involvement

- **Rule.** Build four layers. Notifications carry only the topmost item, state plainly whether attention is required, and arrive where the user already is. The overview keeps the user oriented with the current stage, elapsed time, and any blocking permission, excluding everything not needed right now. The detail view answers a specific question: what is done, what is underway, what remains, why particular steps were chosen, and which tools and sources are in use. The full record supports learning, debugging, compliance, and audit, grouped and navigable in plain language.
- **Boundary.** Few users open the full record, and it still earns its cost: knowing that every action can be retraced contributes to the sense of accountability even unopened. Information priority shifts across the phases, so the same item can be critical at the start and irrelevant during execution.
- **Basis.** practitioner claim.

### AI-PR6 State that the work is asynchronous and design the empty state for the wait

- **Rule.** Where work runs for minutes rather than seconds, say so at the start, set the expectation for the duration, and design the empty state to report that collection is under way rather than showing nothing. Define the longest silence the user will tolerate and pace check-ins to it. Deliver multistep work incrementally so the user can redirect before the whole result is built.
- **Boundary.** A product that looks broken while background work runs is abandoned before it produces anything. The empty state is a first-class surface here, not a fallback.
- **Basis.** tested practice.

### AI-PR7 Show effort when you cannot show step N of M

- **Rule.** A system that alternates reasoning with action until a condition is met has no fixed step count, so a step counter is unavailable by construction. Substitute an attempt counter naming what is currently being tried, or elapsed time. Signal which mode the system is in, because iteration reads as diligence on research and as inefficiency on a request that should have been answered directly.
- **Boundary.** Effort indicators reassure and do not predict. Where the user needs to plan around completion, add a cost or time ceiling and a control to stop at it.
- **Basis.** practitioner claim.

### AI-PR8 Treat live screen visualization as a demonstration surface, not a progress surface

- **Rule.** Watching the system operate a real application teaches capability faster than any description, and it makes tool use concrete enough to verify: the user sees the actual query and the actual cells being changed. Use it in closed environments where users are learning what the system can do, and where every action must be observable for audit.
- **Boundary.** It shows only the present moment, so it supports neither review of what is done nor anticipation of what remains, and continuous watching is impractical for long work. Never make it the only progress method; let the user switch between watching and reading a summary.
- **Basis.** practitioner claim.

### AI-PR9 Disclose cost and limits before consumption

- **Rule.** One control can trigger wildly different computational cost depending on what the user typed. Show the remaining allowance before it is spent, not after. Where the system escalates on its own into an expensive mode, offer an immediate control to take the cheap answer instead. Where a quota is exhausted mid-task, preserve the state, queue what could not run, and make resumption cheap.
- **Boundary.** Converting cost into a product-specific unit softens the feeling of spending, and it works only when the conversion is disclosed at the moment of spending. An abstract unit with a hidden rate is a concealment, not a design.
- **Basis.** tested practice.

### AI-PR10 Re-check latency design whenever the model changes

- **Rule.** A new model shifts response times noticeably, which invalidates a stated duration, a progress animation tuned to a range, and a decision about whether to stream. Re-run the waiting states as part of any model change, and record the dependency in the System spec so it is not discovered in production.
- **Boundary.** Stated durations break under routing, because different requests reach different systems. Give a duration only where the input invites one kind of output; otherwise design a waiting state that stays tolerable across the whole observed range.
- **Basis.** practitioner claim.

---

## 5. Output design

### AI-OU1 Treat the output as a designed artifact, not as an answer

- **Rule.** Output arrives looking complete, and what is missing is invisible: the sources not shown, the alternatives not considered, the assumptions not stated. Those omissions are structural, not defects. Design the surface on that assumption. Signal what is fixed and what is open, give the user tools to inspect, edit, discard, or extend it, and show enough of the reasoning to support judgment without flooding the reader.
- **Boundary.** Every medium needs this. Left unshaped, text arrives without hierarchy, images arrive technically correct and without focus, and video arrives coherent frame by frame and empty as a whole.
- **Basis.** opinion.

### AI-OU2 Specify clarity, because the model does not supply it

- **Rule.** These systems predict a likely continuation and hold no model of readable writing, so output defaults to undifferentiated text unless instructed. Write the hierarchy, the output template, the tone, and an explicit trade-off rule into the system instruction: what the title carries, how sections nest, when lists are used, the paragraph cap, the register, the audience, the rule on jargon, and whether readability or completeness wins when they conflict. Consistent internal logic is what teaches users to navigate output quickly.
- **Boundary.** Over-rigid templates suppress useful flexibility, raise fabrication when the input is messy, and read as compliance text rather than as an answer to this user. Leave room for variation.
- **Basis.** practitioner claim.

### AI-OU3 Instruct the system to declare missing information

- **Rule.** Models fill gaps with plausible content unless told otherwise. Instruct the system to emit a fixed marker stating that an item is unavailable rather than inventing or speculating, and design the interface to render that marker as a visible absence. This is the cheapest high-value output instruction available.
- **Boundary.** A marker that appears constantly reads as a broken product. When the marker rate is high, the missing data is a routing or retrieval problem, not an output problem.
- **Basis.** practitioner claim.

### AI-OU4 Bind sources to individual claims, not to the response

- **Rule.** Attach each claim to its own source with an inline control that opens the origin material at the point of the claim. Where output rests on external data, tools, or links, list them with the name of each source, when it was accessed, and a way to open it. This turns provenance into something operable rather than decorative.
- **Boundary.** Users open sources to branch out as often as to check: to read further, to cite the material in their own work, or to find neighbors. Citations designed only to prove a claim under-serve half their use, so make the source surface a place to continue from.
- **Basis.** tested practice.

### AI-OU5 Ground the answer by naming the lens it was produced through

- **Rule.** Grounding differs from verification. Verification asks whether the claim can be checked; grounding asks why the system made this claim: which system version produced it, which component or tool was responsible, what locale it assumed, what mode it ran in, and what it carried forward from earlier in the session. A wrong locale assumption produces a confident wrong answer that a citation would not catch. Ship a short explanation of what was consulted and what influenced the result, inline or one step away.
- **Boundary.** Where scope determines correctness, convert the silent assumption into a persistent user-owned setting rather than a per-answer label.
- **Basis.** tested practice.

### AI-OU6 Restate the interpretation before acting, scaled by error cost

- **Rule.** Decide whether to confirm before acting by multiplying two things: how often the interpretation is wrong, and what one wrong action costs. Where the wrong result is cheap and instantly visible, act and let the user correct. Where the action leaves the system and reaches another person or the physical world, confirm first. Where the product has a formal language underneath, restate in that language, which lets the user verify and teaches the language by exposure.
- **Boundary.** Drop the restatement when the phrasing came from the system's own suggestion list. Echoing back what the system just proposed is noise. Reserve it for input the system had to interpret.
- **Basis.** practitioner claim.

### AI-OU7 Disclose AI involvement early and frame it as understanding

- **Rule.** Label generated content where it appears, integrate the disclosure early in the interaction rather than appending it, and write it as information rather than as a caution. Pair the label with a lightweight response control so the disclosure doubles as a feedback surface. Design the wording for the users most likely to mistake generated output for human output, not for the median user.
- **Boundary.** Several jurisdictions require that a person be told they are interacting with a machine, and requirements differ by market and by context. One consequence sits inside the usual exception: where the exception applies only when machine interaction is obvious, an interface that mimics a person too well loses the exception. Confirm the governing regime with the product owner and record it in B5.
- **Basis.** tested practice.

### AI-OU8 Never let the interface imply that unmarked means human-authored

- **Rule.** Marking at generation is the workable direction: an invisible signature embedded while the content is produced, or a metadata manifest that travels with the file. Both prove only what the producing system marked. Post-hoc detection is unreliable, performs worse on text by people writing outside their first language, and flags historical human writing. Do not build a consequential interface decision on a detection score, and do not present an unmarked file as verified human work.
- **Boundary.** Text carries the weakest signal, and factual output carries the weakest of all, because a specific date or number leaves the system no free choice among equally valid alternatives. Marking is at its weakest exactly where verification matters most.
- **Basis.** tested practice.

### AI-OU9 Design the refusal, and write down what the system will not produce

- **Rule.** Specify in advance what the system will and will not produce, and design the denial as part of the feature. A refusal is a short decline, a plain reason, and an offer to continue, written in the product's own voice. Flag a disallowed term inline while the user is still typing, and on refusal offer a legitimate nearby alternative rather than a bare no. The failure modes are scolding and cryptic.
- **Boundary.** Assume guardrails leak. No generative system resists persistent reframing, and requests dressed as research or defense commonly get through. Scope is a cheaper defense than filtering: a system narrowed to one body of material fails naturally on out-of-domain requests because the material is not there.
- **Basis.** tested practice.

### AI-OU10 Design the second and third action as well as the first

- **Rule.** The output is a noun; the value is the verb the user performs next. Name the onward actions explicitly: save, buy, book, export, send, cite, open. Test them against four statements in the user's voice: "I can act from here", "I can change it before I act", "I can take several paths and go back", and "I know what happens when I press this and how to return". Offer several options rather than one, because plurality communicates that a choice exists.
- **Boundary.** Mark finality explicitly. Because the output is not reliable by construction, users lean heavily on reviewing before executing, so the boundary between drafting and sending has to be visible in the interface rather than implied by a label.
- **Basis.** practitioner claim.

### AI-OU11 Move to a working surface when the relationship becomes ongoing

- **Rule.** When the user will revise, organize, compare, and return to the output, move it out of the conversation into an editable workspace with spatial freedom, persistent state, and mixed content types. That is where output shifts from machine-produced to human-guided. Keep the workspace linked to the conversation that produced it, expose which version is active, and support returning to any earlier point.
- **Boundary.** A workspace costs state management: version selection, publishing, undo and redo across a fast loop, and an unambiguous answer to which iteration the user is editing. Do not build one for output the user reads once.
- **Basis.** practitioner claim.

### AI-OU12 Support steering rather than restarting

- **Rule.** Users prefer adjusting to starting again, because iteration keeps what already works and restarting discards accumulated direction that the system was using. Ship refinement on selection: a menu of bounded adjustments beside a free-text instruction, scoped so that only the selected region regenerates and the change stays consistent with what surrounds it. Support repeated application as a pacing control, and offer alternates from the same request so the user can compare before committing.
- **Boundary.** Adjustment tooling depends entirely on discovery: users must know the tools exist and know they may select. Refinement improves an output the user already has; it does not substitute for a better initial request.
- **Basis.** tested practice.

### AI-OU13 Switch modality when the answer is not prose

- **Rule.** Let the output change form when the request implies one: a comparison becomes a table, a geographic request becomes a map, a quantity over time becomes a chart, an open exploration becomes a shared surface. Carry the conversation context across the switch. Find the points in the product's own flows where the right answer was never text.
- **Boundary.** A generated chart or table is subject to the chart discipline in the data-dense playbook of references/domains.md: labeled axes, stated aggregation and time grain, denominators, and a table equivalent. A machine-produced chart is not exempt from any of it.
- **Basis.** practitioner claim.

### AI-OU14 In high-stakes domains, use the model to select and route rather than to author

- **Rule.** Where a wrong sentence can harm, constrain generation to a curated set approved by qualified people and let the system choose among approved items rather than compose new ones. The user receives immediate support in language that was reviewed, and the chance of a damaging or fabricated output falls sharply. Generalize the pattern beyond supportive language to any surface where the wording carries clinical, legal, or financial weight.
- **Boundary.** Selection from a library caps expressiveness and cannot cover an unanticipated case. Pair it with a visible route to a person, per the trust-sensitive playbook in references/domains.md.
- **Basis.** practitioner claim.

### AI-OU15 Let the human select the source material for high-stakes summaries

- **Rule.** Decide automatic filtering against manual selection on two questions: can the system reliably distinguish a path that was relevant and fruitless from one that was never relevant, and how much does the document's completeness matter legally. Low-stakes summaries can filter automatically. Documents that may be required or admissible are composed only from material a person marked. The marking surface doubles as a way for a colleague joining late to reach the critical facts.
- **Boundary.** Where the downside of a wrong or unwanted summary is small, default the feature on and keep the settings sparse. The precondition is a genuinely low cost of being wrong, and that precondition comes from B3.
- **Basis.** practitioner claim.

---

## 6. Trust calibration

### AI-TR1 Apply the overreliance boundary condition to every trust decision

- **Rule.** Overreliance is a named design problem with three forms: skill loss from sustained dependence, preference for the system's suggestion over the user's own expertise, and unexamined acceptance of output that missed situational factors a person would weigh. Two mechanisms drive it: agreement with what the user already believed, and early positive experience that sets a lasting expectation. Two findings bound every remedy. Added explanation can raise overreliance rather than improve judgment. A person working with the system can perform worse than either the person or the system alone.
- **Boundary.** These findings do not argue against explanation. They argue that explanation is not self-justifying. Test any explanation feature against decision quality, not against perceived transparency, and remove it when the decisions get worse.
- **Basis.** tested practice.

### AI-TR2 Design verification layers, not persuasion layers

- **Rule.** Ask of every trust feature whether it makes the output easier to check or only easier to believe. Verification layers include inline sources on individual claims, side-by-side comparison, a route to a qualified person, a friction point that interrupts automatic acceptance, and real feedback on decision quality. Persuasion layers include confidence percentages, reassuring language, credential-styled formatting, and explanation written to sound thorough. Ship the first list. Refuse the second.
- **Boundary.** Friction has a budget. Applying it to routine reversible work trains dismissal and removes the protection where it was needed. Place forcing functions at the decisions named in B3 as costly, and nowhere else.
- **Basis.** tested practice.

### AI-TR3 Apply the two-condition test for a human verification layer

- **Rule.** When the output contains objective information and the user will act on or with it, the output needs a secondary human verification layer. Both conditions must hold. This separates subjective work, where usefulness is the measure and confidence is not the question, from consequential work that needs traceable sources, comparison, and a review point.
- **Boundary.** The strong current domain is decisions the user can check quickly. Where checking needs deep expertise the user does not have, the verification layer is a qualified person, not a link.
- **Basis.** practitioner claim.

### AI-TR4 Treat onboarding as the moment trust calibration is set

- **Rule.** Early positive interactions create a lasting expectation that survives later evidence, so the first sessions set the calibration for everything after them. Show a real limitation early, in the ordinary flow, rather than in a disclaimer. State plainly what the system does well, what it does poorly, and whether it is producing a draft or a finished thing.
- **Boundary.** Expectation gaps come from promotion as much as from design. Close the gap with one of four deliberate moves and name which was chosen: target users who accept the current limits, add interventions that guide people within them, invest in improving the capability, or delay the feature until it can meet the expectation.
- **Basis.** tested practice.

### AI-TR5 Design against the machine-neutrality effect and against skill loss

- **Rule.** People treat a statement from a machine as truer and less partial than the same statement from a person, which pushes errors downstream where correction costs more. The opposite failure also occurs, where a correct proposal is rejected because it looks unfamiliar. Users also lose capability in proportion to what they hand over, and the loss accelerates as the system takes on more. Build deliberate points that prompt the user to think, and make the system's limits as visible as its capabilities.
- **Boundary.** Do not paper over user concerns, and do not engineer trust the system has not earned. A product that has to persuade the user to trust it has stated its own finding.
- **Basis.** practitioner claim.

### AI-TR6 Calibrate transparency; more is not better

- **Rule.** The skill is deciding where transparency builds accurate expectations and where it only adds noise, then holding those decisions consistently so the product reads as coherent. Ask three questions of each surface: where are users likely to misread this, what signal would correct them, and how much of the process is worth revealing. Default to the quiet version, scale visibility with stakes, and keep the detail one layer down rather than absent.
- **Boundary.** Consistency matters more than the level chosen. A product that explains itself heavily on one surface and not at all on the next teaches that the explanation is decoration.
- **Basis.** practitioner claim.

### AI-TR7 Keep the seams

- **Rule.** A surface with no visible seams reinforces the belief that the user is talking to a mind rather than operating a statistical system, which is the source of most of the misconceptions in AI-DI8. Keep the joins visible: name the mode, name the scope, name the source, name what was assumed. Seams are how a user builds an accurate model of what the thing is.
- **Boundary.** Visible seams are not raw internals. Expose the joins in the user's terms; expose the architecture to nobody.
- **Basis.** opinion.

---

## 7. Uncertainty display

### AI-UN1 Replace the confidence question with the validation question

- **Rule.** Rather than surfacing an abstract confidence figure, ask whether the user can independently check this. When they can, route them to the check with sources, evidence, or a comparison. When they cannot, stop presenting the output as authoritative and mark the claim in language as apparent or hard to confirm. This single move converts an unanswerable display problem into a routing decision.
- **Boundary.** Hedged language is not a substitute for a route. Marking a claim as uncertain and offering no way to resolve it moves the burden to the user without giving them a tool.
- **Basis.** practitioner claim.

### AI-UN2 Distinguish a self-reported score from a measured interval

- **Rule.** A confidence number attached to open-ended generated content is usually derived from the likelihood of the next unit of text, which states that the wording is a probable continuation rather than that the statement is correct. It feels precise and cannot be inspected, and it compresses several different kinds of reasoning into one figure. Do not display it. A statistical interval on a measured quantity is a different object: a forecast band, a fit measure, or a match score against a labeled reference set has a method that can be named and repeated. Display those, and name the method beside the number.
- **Boundary.** The test is whether the method is inspectable and reproducible by someone outside the team. When it is not, the number is a feeling with a decimal point.
- **Tension.** One line of practice rejects confidence display outright; another builds interfaces around confidence bands, fit measures, and match thresholds. Resolution: the rejection covers self-reported scores over generated content, and the endorsement covers measured intervals over quantities. Classify the number before deciding whether it can appear.
- **Basis.** tested practice.

### AI-UN3 Use the standard grammar for a forecast

- **Rule.** Solid line for observed values, dashed line for predicted values, a marker at the present moment, and a shaded band that widens with distance from now, which is the visual statement that uncertainty grows. Say plainly that the band states probability rather than a promise. Show the fit measure beside the forecast and state what it hides.
- **Boundary.** Match the forecast's form to the underlying variable's form. Where the quantity is shown as bars, forecast it as bars. A forecast rendered in a form the user does not use for the actual value invites a comparison error.
- **Basis.** tested practice.

### AI-UN4 Choose the fit measure by which direction the use case punishes

- **Rule.** A squared fit measure discards the direction of error. Where over-shooting and under-shooting carry different consequences, use a signed measure instead, and ask the domain experts and the users which direction the use case punishes before choosing. Force an explicit team agreement on the asymmetry, then tune toward it.
- **Boundary.** The asymmetry belongs in B3 as part of the cost of error. A model tuned to an asymmetry that nobody wrote down will be retuned by whoever notices it next.
- **Basis.** practitioner claim.

### AI-UN5 Check the prediction against physical and domain reality

- **Rule.** A fitted curve that predicts something the world cannot do is a failure regardless of its fit score. Assign someone the job of asking whether the predicted shape is possible. Where the input signal is intermittent and the prediction is continuous, or where a quantity reverses a direction it cannot reverse, the model is wrong and the display would present the error as a finding.
- **Boundary.** This check is a design responsibility because the display is where the impossibility becomes visible. Reading the model's own output for contradictions costs minutes and saves a shipped falsehood.
- **Basis.** tested practice.

### AI-UN6 State tolerance when precision does not change the decision

- **Rule.** Separate precision, meaning consistency across repeated measurements, from accuracy, meaning closeness to the true value, and ask which one the user's decision actually needs. Where being off in either direction does not change what the user does, state the tolerance in the interface rather than implying a precision the system does not have.
- **Boundary.** This is the hinge that rescues projects built to chase an accuracy the user never needed. Ask it in the interview at Topic 3 and record the answer in B3.
- **Basis.** tested practice.

---

## 8. Control and autonomy

### AI-CO1 Choose silent against visible planning by stakes

- **Rule.** Ship both modes. For high-stakes or expensive work, show the plan before execution, because relaunching after a wrong turn is costly. For routine work, plan silently and deliver. A clean trigger is a threshold: present the plan when the task crosses a stated bound of cost, time, or required access, and skip it below.
- **Boundary.** Timing matters more than format. A numbered list, a short summary, or an outline all work; a plan shown after work begins does not, because the user cannot influence it. The invariant is that a user must always be able to trace how their intent became action when that traceability matters.
- **Basis.** practitioner claim.

### AI-CO2 Set plan granularity by task duration

- **Rule.** Too coarse and the plan reveals nothing; too fine and the user drowns. `working default` For a task under a minute, three steps or fewer. For work running several minutes, group into phases and reveal substeps as each phase opens. Report position within the plan continuously, naming the current step and the total, so the user can estimate the remaining time.
- **Boundary.** Where conditional work exists, show the main path and explain a branch only when the system takes it. Presenting every possible branch makes the plan too convoluted to evaluate.
- **Basis.** practitioner claim.

### AI-CO3 Treat the plan as a scope contract and surface every change to it

- **Rule.** A plan sets what the system will and will not do, and approval, explicit or by silence, is agreement to that scope. It prevents the system doing much more or much less than expected. When the plan changes during execution because a dependency failed or a better route appeared, name the blocked step, explain why the change is needed, and present the options rather than proceeding.
- **Boundary.** A plan that names no specific deliverable and no specific count is not a contract. Write the plan in the units the user will inspect.
- **Basis.** practitioner claim.

### AI-CO4 Build checkpoints, and answer three questions at every one

- **Rule.** A checkpoint is a deliberate pause in multistep work that shows progress, confirms an assumption, or requests approval, and divides continuous work into reviewable segments. Natural firing points: a plan has been produced, a body of material has been analyzed, or an action is about to run that cannot be undone. At every checkpoint the user must know what the system is waiting for, what happens next, and what choices exist. Use those three as the acceptance test for every pause state.
- **Boundary.** Checkpoints that fire on routine reversible steps convert autonomy into a click-through. Fire on irreversibility, on a confidence drop, or on a designer-placed decision, and nowhere else.
- **Basis.** practitioner claim.

### AI-CO5 Make rollback and intermediate output behave predictably

- **Rule.** Rollback returns the user to an earlier checkpoint and works like version history: a saved state list, a comparison of what changed, and a clear statement of what a restore keeps and what it loses. Restoring an earlier version never deletes the current one; it creates a new branch. Intermediate outputs between checkpoints are labeled provisional and linked to the step that produced them, and a user edit to an intermediate output becomes input to the next stage rather than overwriting the original.
- **Boundary.** Reversibility is a visibility property as much as a technical one. A system that can undo and does not say so buys none of the confidence that undo exists to buy.
- **Basis.** practitioner claim.

### AI-CO6 Grade permissions by consequence and explain each request

- **Rule.** Offer a scope ladder rather than a yes or no: material supplied in this exchange, material in this project, everything. Grade read access by disclosure risk rather than by mutability: a read that exposes private records, credentials, or proprietary material to the model or to an external processor is itself the consequential act, so weigh sensitivity, scope, destination, and prior authorization, pass without approval only when all four are low or already granted, and ask for explicit consent whenever data would cross a boundary the user has not approved. A change to the user's material asks each time or holds a grant that ends with the session; an action that reaches outside the product asks with a named scope. Every request explains what is being accessed, why, and how to revoke it, and revocation is as easy as granting. Keep placement, wording, and iconography identical across every request so users learn what consent looks like here.
- **Boundary.** At volume, asking at every step is inefficient and teaches dismissal, so offer a persistent grant scoped to a specific area and a specific action. A settings-level permanent opt-out creates its own problem: the user forgets the setting exists and blames the product for missing capability. Surface the active constraint at the moment its absence matters.
- **Basis.** tested practice.

### AI-CO7 Escalate only three categories of decision

- **Rule.** Bring the user in for a choice between valid alternatives where the trade-off is subjective, an ambiguity the system cannot resolve, or an action with lasting consequences. Everything else proceeds. Make these moments read as collaboration rather than as system failure.
- **Boundary.** Escalating more defeats the autonomy the user delegated for. Escalating less turns the first three categories into decisions the system made on the user's behalf without telling them.
- **Basis.** tested practice.

### AI-CO8 Design interruptibility, resumption, and a movable autonomy boundary

- **Rule.** The system is stoppable at any moment without corrupting work or losing progress, which requires designing the safe pause points as part of the architecture. On pause, show what is complete, what is in progress, and what remains, and allow adjusting the plan, changing parameters, or taking over by hand from that point. Make the line between what runs independently and what needs approval explicit and movable, because a new user wants confirmation for everything and an experienced user grants broad autonomy for routine work.
- **Boundary.** Add start, stop, and pause to any loop that runs without a synchronous reply. Without them the named failure is activity that keeps consuming resources with no way to halt it.
- **Basis.** practitioner claim.

### AI-CO9 Set temporal boundaries alongside functional ones

- **Rule.** Users should be able to say when the system may act as well as what it may do. Some work runs immediately, some waits for working hours, some proceeds once a prerequisite clears, and some needs an explicit trigger. Make the time boundary as visible as the capability boundary.
- **Boundary.** A temporal boundary is a promise about the future, so it needs a visible record of what is scheduled and a way to cancel before it fires.
- **Basis.** practitioner claim.

### AI-CO10 Hide the coordination structure until it fails

- **Rule.** When several components divide the work, users care about results rather than internal structure, so show task-level progress and abstract the arrangement away. At failure the structure becomes relevant: name which component failed, pair it with the recovery options available, and where the work is complex enough, show a board of components in four states, working, complete, waiting, and failed, with a one-line description each. That explains why progress appears uneven without asking the user to learn coordination.
- **Boundary.** When components disagree, show the competing positions and let the user choose rather than resolving silently. A coordination conflict is the point where human judgment adds the most value.
- **Basis.** practitioner claim.

### AI-CO11 Expect an autonomous system to lean toward action, and gate the expensive moves

- **Rule.** Systems that pursue a goal do not tire and are tuned to find things, which means they will try options without weighing the cost of a wrong attempt. Build approval gates for exploration that could balloon operating cost, take an irreversible step, or cause harm. Where the work is investigative, use the human accept-and-discard decisions on each finding as the steering signal that redirects the next round.
- **Boundary.** The gate belongs where the cost lands, not at every step. Gating cheap reversible exploration removes the reason to delegate.
- **Basis.** opinion.

### AI-CO12 Clarify before executing when the task is complex, subjective, or expensive

- **Rule.** Insert a short clarification for work that is ambiguous, subjective, or heavy: two or three focused questions, answerable by selecting rather than typing, covering the choices that genuinely change the outcome. It buys accuracy and it shows the user which details matter. Where the work consumes a meaningful part of a quota, the confirmation also reassures that the spend will be well used.
- **Boundary.** Make it cheap to answer or it will be skipped. A clarification form that costs more than the error it prevents is a net loss, and not every request needs one.
- **Basis.** tested practice.

### AI-CO13 Never remove the manual override

- **Rule.** Where the system tunes its own thresholds, sensitivity, or schedule, keep a manual control that wins. Self-tuning becomes mandatory at scale and it is not a reason to remove the override; it is the reason the override matters. Where a setting produces noise during an unusual period, put the correction at the point of pain, on the item itself, rather than in a configuration screen the user will not find.
- **Boundary.** Surface the consequential control rather than burying it in advanced settings, and express it in outcomes rather than in statistics. A control stated as a percentile is a control most users cannot reason about.
- **Basis.** practitioner claim.

---

## 9. Error and recovery

### AI-ER1 Plan verification affordances for the failures that do not look like failures

- **Rule.** Conventional error design assumes a detectable fault. These systems produce confident, well-formed, correctly formatted output when they are wrong, so there is no error state to show and the system cannot warn anyone because it does not know. Clarity, recoverability, and graceful degradation cover only the errors the system can catch. For the rest, build friction that prompts checking, surface uncertainty where it exists, and establish that questioning the output is part of the process rather than a sign of malfunction.
- **Boundary.** The friction is placed by error cost from B3, not spread evenly. See AI-TR2.
- **Basis.** opinion.

### AI-ER2 Name the scope of a failure, because users guess wrong

- **Rule.** With AI the system often detects that something failed while the cause stays unclear: the request may have been too complex, the available context may have been exceeded, or a retry may simply succeed. Absent a clear statement, users assume the problem is global, or assume they hit a usage cap. State which it is. Write local errors in plain, specific language that names the failed action and offers a concrete alternative, rather than showing a status number or a raw policy string.
- **Boundary.** AI error messages cannot be as precise as conventional ones, and pretending otherwise produces a confident wrong diagnosis. Name what is known, name what is not, and give the next move. Follow the message anatomy in references/foundations.md section 10.2.
- **Basis.** practitioner claim.

### AI-ER3 Redefine recovery as preserving context, not restoring state

- **Rule.** Generative output was never fixed, so it cannot be restored the way a saved form can. Recovery means preserving enough that the user can move in a new direction without starting over: the request, the prior turns, and the partial output, treated as a foundation to build on rather than a state to return to. Ship checkpoints so users can lock in progress before experimenting further.
- **Boundary.** Losing a generated result is losing something unrepeatable, which makes this matter more here than in conventional software. Autosave semantics carried over unchanged will quietly fail.
- **Basis.** practitioner claim.

### AI-ER4 Build the edit-and-retry loop as a first-class pattern

- **Rule.** Retry means generate again, which may be better, worse, or merely different, and the input can be perfectly valid and still produce an unsatisfying result with no field to mark as invalid. Give the user quick access to recent requests so a small change is one action away, and let them retry against a different mode or capability with minimal effort. This lets the user apply what they just learned immediately.
- **Boundary.** Do not present a plain retry control as the primary recovery. An identical retry on an identical input is a lottery ticket, and offering it as the fix teaches the user that the product has no answer.
- **Basis.** practitioner claim.

### AI-ER5 Never make the recovery action a memory item

- **Rule.** The correct move must be recognizable on screen at the moment it is needed, not remembered from training. Count how many procedures could plausibly match the symptom your system produces and where the correct one sits in that list. A recovery path that is correct and buried is not a recovery path. Where a procedure must be recalled, keep it short, free of conditional branches, and visible in the surface that reports the failure.
- **Boundary.** Moving the procedure onto a reference card addresses the symptom and not the interaction. The design obligation is to make the option present, not to make the manual easier to reach.
- **Basis.** tested practice.

### AI-ER6 Budget diagnosis time from a case where recovery succeeded

- **Rule.** Take the realistic time to diagnose the failure from an instance where a person actually recovered, including the conditions that made it possible, and design against that number rather than against the best case. Count the simultaneous signals your failure mode produces, including the ones no one designed, and confirm the design does not require behavior beyond what a person under load can deliver.
- **Boundary.** The count is per failure mode, not per product. A system with one alarming failure and one silent one has two separate budgets.
- **Basis.** tested practice.

### AI-ER7 Do not let automation act silently

- **Rule.** A system acting in the background without communicating with the people accountable for the outcome is the recurring root cause in automation failure, and it comes from assuming the system will behave properly. Design the system's disclosure of its own state as a first-class requirement, including what it is doing, what it just did on its own, and what it changed.
- **Boundary.** Disclosure is not a log. It is a statement placed where the accountable person is looking, at the time the action matters.
- **Basis.** tested practice.

### AI-ER8 Keep failure inside the working rhythm

- **Rule.** When a step fails or returns something unusable, record it at the checkpoint and present it as part of the ongoing work rather than as a system-level break. Show what caused it and offer retry, skip, or revise. Where a tool call fails, say what could not be done and why in one line, and offer two exits, so the user learns something happened without concluding the product is broken.
- **Boundary.** Communicate three things first, in order: what happened, whether it is recoverable, and what the user should do. Technical detail belongs one layer deeper and must not compete with those three.
- **Basis.** practitioner claim.

---

## 10. Feedback capture

### AI-FB1 Ask for the judgment at the point of the output

- **Rule.** Put the response control beside the thing being judged, not in a survey. Where the system produces classifications or alerts, ask the user to mark each as correct or incorrect and feed the labels back, because that improves detection without asking anyone to understand the statistics underneath. Pair the AI-generated label from AI-OU7 with the control so the disclosure and the feedback share one surface.
- **Boundary.** A control that changes nothing visible teaches that feedback is theatre. Either show what the label did or state where it goes.
- **Basis.** practitioner claim.

### AI-FB2 Treat every selection as a labeled preference

- **Rule.** Suggestion surfaces decay when they are static. Retrain the suggestion set continuously on what users actually select, and build next-step suggestions from the combination of the material in view and the specific request just made, rather than from similarity alone. A system that reads the result set can point at what is unusual in this particular answer; a similarity engine can only offer what others asked.
- **Boundary.** Selection data measures what was offered as much as what was wanted. Watch what the ranked set systematically omits as well as what it contains, per AI-ET2.
- **Basis.** practitioner claim.

### AI-FB3 Use accept and discard as the steering signal for autonomous work

- **Rule.** In investigative or agentic flows, put accept and discard on every proposed finding and let those decisions redirect the next round. Accepting moves the item into the accumulating record, which both preserves the evidence and steers the search into a different part of the problem. Human relevance judgment is the mechanism that stops the system returning more of the same.
- **Boundary.** This works only when the next round visibly changes. Steering controls that do not alter behavior are worse than no controls, because they claim influence that does not exist.
- **Basis.** tested practice.

### AI-FB4 Make rejection memory the minimum bar for proactive help

- **Rule.** Proactive help must satisfy four conditions: be genuinely useful, arrive when needed rather than when convenient for the system, adapt from experience rather than repeating the same offer, and carry enough capability to finish what it offers. A system that cannot register that this exact suggestion has been dismissed repeatedly fails the third and will be remembered for it.
- **Boundary.** Rejection memory is per suggestion and per context, not per feature. Suppressing the whole feature after one dismissal is the opposite error.
- **Basis.** practitioner claim.

### AI-FB5 Route production feedback as three separate streams

- **Rule.** After release, separate what users report, what the system's own behavior reveals, and what new data the running product generates, and route each into the design loop as its own input. These systems are trained rather than programmed, so general availability is where learning from real use begins. Plan the post-release loop as part of the design.
- **Boundary.** Merging the streams hides which one moved. A quality complaint caused by a data gap and one caused by an interface gap look identical in a single feedback queue.
- **Basis.** practitioner claim.

---

## 11. Evaluation and testing before building

### AI-EV1 Draw the story before writing requirements

- **Rule.** Draw the use case as a short sequence of rough panels before any requirement is written. A written use case hides gaps; a drawn one makes them visible. The test is whether the last panel follows from the middle panels. When it does not, the product logic is broken and the team learned it before spending build time. Keep the drawing deliberately rough, because polish invites critique of the art and creates attachment to an unvalidated idea.
- **Boundary.** Calibrate the final panel to a realistic payoff. Overstated delight in the closing panel destroys the story's credibility with stakeholders and users alike. Show the feeling and let the reader infer the value.
- **Basis.** tested practice.

### AI-EV2 Draw the system model as a group, and list what is missing

- **Rule.** Build the model in one session with the product, design, engineering, and data roles present, because each touches a different part and a solo diagram encodes one partial view. Place the system in the middle, label the inputs on the left with the type and the origin of each, note which are self-reported or purchased, write the derived inputs below, label the predictions on the right, and mark the controls the user can actually turn. Then list the data you do not have and how you would obtain it. The discussion is the deliverable.
- **Boundary.** Ask which internal boundaries you would have to cross to complete the model, and then ask whether you should. Predictive reach grows quickly with combined inputs, and it becomes a liability question at the same speed.
- **Basis.** tested practice.

### AI-EV3 Use a vision prototype to expose the wrong question, and keep it out of the sprint

- **Rule.** Run the session with permission to ask uncomfortable questions, because the more uncomfortable the question, the closer it sits to the center of the problem. Assume realistic constraints and ask what data exists against what is wishful. Temporarily assume the capability is perfect and ask what you would then deliver, and work out feasibility afterward. Ask what would make this valuable, then ask again, then ask what would give you that information.
- **Boundary.** Seven ways to waste one: aiming at a horizon two sprints away rather than years out; showing a set of screens instead of one flow that ends where the user receives the benefit; handing over a file rather than a short narrated walk-through that opens in the user's own voice; using invented filler instead of real steps, plausible names, and industry terms; chasing corner cases; confusing the vision with the first shippable version; and getting attached to the outcome.
- **Basis.** tested practice.

### AI-EV4 Test with a rough artifact plus a live model, not with a polished mock

- **Rule.** Model output is interactive and depends on what the user says, so it is tedious to fake and a polished clickable mock leaves the actual output untested, which is the substance of the product. Run the session in four moves: walk the participant through the rough artifact so they understand the situation and note every confusion; have them state the questions they would actually ask here; run the model live against their own questions and ask how that output should sit inside the interface; then look at the data together and ask what is missing and how it could be obtained. Script at least one stimulus whose output is wrong in the direction B3 punishes, and watch whether the participant follows it; a design whose participants follow the wrong output has failed the test regardless of every other result.
- **Boundary.** Match fidelity to certainty. Rough artifacts invite change and finished ones prohibit it, and roughness is what allows co-creating a missing screen live with the participant. Introduce your own prepared alternative only after the participant has expressed theirs, because asking first anchors them.
- **Basis.** practitioner claim.

### AI-EV5 Iterate interface, model, and data together

- **Rule.** None of the three can be finished first, because each constrains the other two. Interface iteration produces model requirements; a quick rough proof of concept produces data requirements; the needed data turns out to be missing, biased, or restricted, which constrains the model, which removes an experience users wanted, which forces a design change. Every arrow in that loop is a design decision. Add a periodic rough proof of concept whose only question is whether the capability produces the outcome.
- **Boundary.** Make the handoff to production an explicit separate step, because exploratory work and production hardening are different activities. Handoff needs field sizes, option values, defaults, sort orders, and the corner cases found during testing.
- **Basis.** practitioner claim.

### AI-EV6 Triage the research methods by what actually transfers

- **Rule.** Expect routine scripted work, routine surveys, and research data management to automate, and re-tool if that is your main trade. Expect competitive review and use-case identification to be heavily augmented and much faster. Expect workshop leadership, formative research, field study, direct observation, and vision prototyping to resist both, because the value there is tying sensory input together into something nobody wrote down. Expect three skills not to transfer at all: reading the context that changes an answer, noticing when behavior contradicts words, and rewriting the session mid-flight to chase an outlier.
- **Boundary.** Watch for language and region bias in any model-assisted analysis, because coverage skews toward widely published languages and better-covered populations. Do not trust automated sentiment scoring on humor, allegory, or sarcasm. Expect fabricated or misattributed sources in synthesis output and check them.
- **Basis.** opinion.

### AI-EV7 Do not substitute generated material for real participants

- **Rule.** Simulated participants mimic typical behavior, and the reason to research your own users is that they are not typical. A simulated participant also cannot buy the product. Do not treat an automated heuristic pass as a replacement for testing or for design, because heuristics guide what to ask rather than answer it. Do not generate personas, because the value of persona work is the discussion and shared understanding it produces, and arriving at the artifact faster removes the part that produced the value.
- **Boundary.** One endorsed use exists: a difficult simulated participant is a legitimate training instrument for inexperienced moderators. Scripted output is also legitimate as test stimulus, provided engineers keep it realistic for the model actually in use. Stimulus is not evidence.
- **Basis.** opinion.

### AI-EV8 Do not accept a benchmark score as evidence of a user-facing behavior

- **Rule.** Training determines what a capability can do; evaluation reveals what it does in practice, and most published tests are narrow by design. High scores do not guarantee real-world reliability, and some test items may overlap with training material. Require a plain capability digest from engineering or product before feature design starts, and attach a technical partner to the design work, because capability shifts faster than a design team can track.
- **Boundary.** Read the published safety or system documentation for the capability in use and design to its stated boundary. Fluency in a domain is not authorization to ship in that domain, and a stated unsuitability holds even when the output reads well.
- **Basis.** tested practice.

### AI-EV9 Generate options without anchoring

- **Rule.** Take one direction as far as it comfortably goes, sketch the far end, then stop and pivot to a different direction. The far-end sketch is what gives the group a legitimate way to abandon an idea that is going well, which is the move teams otherwise refuse. Stop a direction the moment suggestions retrace covered ground: arguing about which edge a panel sits on, or choosing control labels and colors, both signal that the group has switched from exploring to refining.
- **Boundary.** Expect the valuable idea to arrive by recombination rather than invention. Prime new directions by asking how adjacent product categories solve this, how organizations with distinct design cultures would solve it, and what the product would be as a completely different modality.
- **Basis.** practitioner claim.

### AI-EV10 Audit the shipped recommendation surface against a real account

- **Rule.** Walk your own recommendation or ranking surface using a real history, because the failure modes are obvious on inspection and invisible in aggregate measures. Name the classes and design against each: recommending more of a durable item just bought, treating a one-time or gift purchase as an ongoing preference, treating a single view as intent, and inferring an interest from an adjacent purchase that does not generalize.
- **Boundary.** Expect an ambiguous request to resolve differently across devices and surfaces, and decide whether that is acceptable before shipping. Loose layouts host machine output well because they have no strict rules, and that same looseness is what lets the result drift.
- **Basis.** tested practice.

---

## 12. Ethics, bias probes, and the refuse list

### AI-ET1 Assume bias and make the design question how it reaches this experience

- **Rule.** Treat bias as the operating assumption rather than a finding to be established per project, and convert it into a specific question: how does this skew affect this user, on this surface, in this decision. Screen every prediction the product could make for uses that harm the person who supplied the data, and ask directly whether what is being predicted is ethical and how the system could be misused.
- **Boundary.** Data is often used by a party that did not collect it, and for a purpose it was not collected for. The screen applies to what the system makes possible, beyond what the roadmap currently plans.
- **Basis.** practitioner claim.

### AI-ET2 Run the probe yourself, and look first for what is absent

- **Rule.** Run your own product's representative requests before shipping and inspect the output as a set. Look for what the results systematically omit rather than for what is wrong in any one of them, because absence is the harder skew to notice: nothing on screen looks incorrect. Correct at the request level where you can, since naming the missing attributes in the request often produces the representation the default output left out.
- **Boundary.** State what the finding does not imply. A skew in one sample does not require that output match any population figure or split evenly. The claim is that the skew exists, is large, and will reach the product unexamined.
- **Basis.** tested practice.

### AI-ET3 Answer privacy inside the feature, not in the documentation

- **Rule.** Users want to know whether their content trains the system and who can read what they typed, and they want it where the feature runs. Make it plain when something is recorded, when it is transcribed, and when a person will read it. State the position in the surface rather than in a policy the user has to go find.
- **Boundary.** Do not rely on role-based access alone over content a model can retrieve. Run a data-flow check rather than assuming one architecture: what is retained and for how long, whether entries train the model, which retrieval paths exist and who is authorized on each, where tenant boundaries sit, and which processors can read the material in transit or at rest. Isolation on a separate instance is the remedy for the threat conditions that genuinely require it, such as material absorbed into shared weights or a retrieval path that cannot enforce authorization, never a default posture.
- **Basis.** practitioner claim.

### AI-ET4 Treat sort order as an ethical surface

- **Rule.** Ask how the selection is made, how many ranking methods are running, which top items each one contributes, and how the ranking connects to the way the business earns money. Name the conflict between what the ranking does for the user and what it does for revenue out loud, in the deliverable, because engagement-maximizing order and user welfare are not aligned by default.
- **Boundary.** Give genuinely new items an explicit allowance, because raw volume always favors the established and a single-metric sort buries anything accelerating from a small base. Production ranking normally runs more than one method and merges the outputs into one visible list.
- **Basis.** practitioner claim.

### AI-ET5 Count the model calls and ask first whether a model is needed

- **Rule.** Every call carries a real resource cost. Reduce calls where the outcome does not change, cache what repeats, and ask at each surface whether a deterministic method reaches the same result. This is the operational form of AI-EX1.
- **Boundary.** Where the product publishes a cost or sustainability position, state the method behind any figure and keep the claim inside what the method supports. Do not publish an environmental figure the team cannot reproduce.
- **Basis.** opinion.

### AI-ET6 Bake the ethical property into the interface, and argue it in incentives

- **Rule.** The parts within a designer's authority are concrete: users can see how a decision was reached, users can give feedback that changes it, users can modify or opt out of a specific automated behavior, users know what is stored and can reach or remove it, and it is clear which parts of an output were machine-produced. Make those decisions directly. When a stakeholder pushes back, argue in terms of their incentives, naming how the unintended consequence reaches cost, liability, or reputation.
- **Boundary.** Test for ethical impact continuously and with a mixed group, connect it to the value table in AI-EX5 by asking what each of the four outcome cells implies, and try to get around your own safeguards, because framings claiming academic interest or an absurd premise are often the easy route through.
- **Basis.** practitioner claim.

### AI-ET7 The refuse list for AI features

- **Rule.** Refuse every item below, regardless of the domain playbook, the register, and the reason offered. Each occurrence is a Blocking finding at the critique gate with no acceptance path.
- **Boundary.** The list adds to the domain refuse lists in references/domains.md; it does not replace them. A product matched to a playbook honors both lists, and the stricter reading wins where they overlap.
- **Basis.** opinion.

Refused:

- Presenting a self-reported confidence figure over generated content as a measure of correctness.
- Attributed quotations, customer names, case outcomes, or metrics the system produced rather than retrieved, in any shipped surface. This is also a blocking tell under AG-P3 in references/anti-generic.md.
- A generated summary, score, or classification of a person presented as a verdict without that person's confirmation, in any product covered by the trust-sensitive playbook.
- Diagnostic, prognostic, legal, or investment conclusions stated as fact by a generative surface.
- A persona that claims feeling, memory, professional credentials, or human identity it does not have, on any surface where a user could reasonably act on the claim.
- Interface realism used to defeat a disclosure obligation, including declining to state that the counterpart is a machine because the product mimics a person well.
- Post-hoc AI-detection scores used to make a consequential decision about a person, including academic, employment, or moderation outcomes.
- Silent capability changes on a surface where the user built a workflow, shipped with no statement of what changed.
- Training on user content without a plain statement at the point of entry and a real way to decline.
- An autonomous action with lasting consequences taken with no approval point, no record, and no reversal path.
- Engagement mechanics attached to an AI feature: streaks, notification schedules tuned to return rate, or celebratory motion on a routine machine output.
- A feedback control that changes nothing, presented as a way for the user to improve the system.

---

## Applying this file at the critique gate

The Step 7 AI-product check in references/critique.md walks five questions: is trust calibrated, is uncertainty represented honestly, is control real, is error and recovery designed for failures that do not look like failures, and is feedback captured where the judgment is made. Every finding names the entry ID here, the severity, the B-ID it traces to, and the fix or the acceptance reason.
