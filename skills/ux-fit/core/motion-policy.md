# Motion policy

This is the admission contract for motion. It complements the values in references/foundations.md section 9, the derivation table in references/craft.md section 7, and AG-M1 and AG-M2 in references/anti-generic.md.

## Binding rules

### MOTION-1 Purpose before effect

Admit motion only when it communicates feedback, state, spatial continuity, progress, or one product-specific narrative idea. Decoration alone does not pass.

### MOTION-2 Diagnosis trace

Every admitted effect traces to a B-ID. B3 caps amplitude and interruption. B6 selects the duration and easing family. B1 or B7 supplies any narrative purpose.

### MOTION-3 Content survives

Content and controls remain present, readable, focusable, and usable if animation code does not run. Motion may clarify a state change; it may not create access to the state.

### MOTION-4 Reduced variant

Every effect has a reduced-motion variant. Remove transit, parallax, view scaling, and nonessential travel. Keep the state change through the lower-risk treatment defined in references/foundations.md section 9.3.

### MOTION-5 Scroll boundary

Repeated section reveals are refused. One deliberate scroll-linked moment per surface may pass when it carries a product-specific idea, the content is visible before the trigger, and the reduced variant presents the final state immediately.

### MOTION-6 Stable interaction

Do not move a target while a person is reaching for it. Do not delay a primary action, error, warning, consent, transaction, or other consequential content. Do not introduce layout shift to stage an effect.

### MOTION-7 Evidence boundary

A specification can pass this contract at design stage. Only rendered checks on the supported devices and input modes in B2 can verify behavior, accessibility, and performance.

## Motion decision record

Write one record for each admitted effect or coordinated effect family. If the System spec explicitly states that no animation ships, no record is needed.

```markdown
### Motion decision M<n>
- Surface: page, view, flow, or component
- Purpose: feedback, state, continuity, progress, or narrative
- Trigger: event that starts the effect
- Trace: B-ID and the product fact that admits it
- Content before motion: how content remains present and usable
- Reduced variant: the final-state treatment with transit removed
- No-motion fallback: behavior when animation does not run
- Effect budget: implementation and device budget derived from B2 and B5
- Verification: observable scenario, device class, input mode, and expected result
```

## Loading and progress

Loading animation is feedback, not decoration. Select it from the duration and predictability rules in references/foundations.md section 8. A progress treatment that invents certainty, stalls, or competes with useful content is a finding.
