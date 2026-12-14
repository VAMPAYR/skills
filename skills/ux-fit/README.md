# ux-fit

Design direction fitted to one product. The skill interviews or ingests before it designs, writes a Design Brief, and traces every later decision, from direction to token values, back to that brief.

## Purpose

ux-fit turns a product description, a repo, or a live interview into UI and UX direction specific to that product: candidate directions with rationale, a token-level system spec with real constants, domain cautions, and a critique pass that blocks generic output. It serves new product design, redesigns, review-only engagements, and single-flow work.

## What makes it different

Generic AI design output applies the same defaults to every product: the same type pairing, the same gradient, the same three-card layout. ux-fit runs a diagnosis first. It asks what the product is, who uses it, what a mistake costs, what already works, and what the design must make visible; it writes the answers into a Design Brief; and it requires every visual decision to cite that brief. Existing strengths are identified and kept rather than restyled away. The result reads as designed for this product, and a reader can check the reason behind each choice.

## Install

The source of truth is `skills/ux-fit` in this repository, wherever the checkout lives. Set the source path once, then install by junction so the installed copy tracks the checkout:

```powershell
$source = "<checkout-root>\skills\ux-fit"   # the folder that contains SKILL.md
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills" | Out-Null
New-Item -ItemType Junction -Path "$env:USERPROFILE\.agents\skills\ux-fit" -Target $source
```

Copy fallback, when a junction is unavailable:

```powershell
Copy-Item -Recurse $source "$env:USERPROFILE\.agents\skills\ux-fit"
```

Verify the install:

```powershell
Get-Item "$env:USERPROFILE\.agents\skills\ux-fit" | Select-Object FullName, LinkType, Target
```

A junction shows LinkType Junction with the repo path as Target. A copy shows an empty LinkType; verify parity against the repo with a recursive diff when in doubt.

For another skill host, point that host at the same folder or copy the complete ux-fit folder. A host that cannot execute scripts follows the manual route in SKILL.md.

## Invocation

The skill triggers on natural design asks. Examples:

- "Design the UI for a clinic scheduling app used by nurses on shared tablets."
- "Improve the UX of this settings flow. Users report that it feels crowded."
- "Review this landing page before launch."
- "Give a design direction for an AI writing tool."

Name it directly when needed: "Use ux-fit to design the onboarding flow."

On invocation the skill first detects what is known, interviews only for what is missing, then delivers the artifacts for the engagement type.

## Programmable execution

The model still diagnoses the product and selects a direction. Deterministic helpers handle work that should not depend on memory:

- `scripts/context_router.py` emits exact canonical sections for one engagement phase and refuses silent context truncation.
- `scripts/artifact_validator.py` checks B1 through B11, engagement outputs, direction counts, traces, declared defaults, critique closure, and private paths.
- `scripts/motion_audit.py` validates motion decision records and scans frontend source for missing reduced-motion handling and likely generic or high-risk effects.
- `scripts/audit_skill.py` checks routes, budgets, contracts, links, canonical motion rules, and distributable privacy.

List routes:

```powershell
python scripts/context_router.py --list
```

Load one phase with a motion decision:

```powershell
python scripts/context_router.py --engagement redesign --phase system --trigger motion
```

For a frontend implementation or interaction review, load the focused craft guidance only when needed:

```powershell
python scripts/context_router.py --engagement improve --phase critique --trigger implementation-craft
```

Validate completed artifacts:

```powershell
python scripts/artifact_validator.py --engagement redesign --mode internal design-output.md
```

Audit implemented motion:

```powershell
python scripts/motion_audit.py --spec system-spec.md --source src
```

Static gates report contract or source evidence. They never report rendered accessibility, usability, or performance as verified.

## Motion rule

Animation is admitted only when it communicates feedback, state, continuity, progress, or one product-specific narrative idea. Repeated section fade-ups are refused. A single scroll-linked moment may pass when content remains visible before it runs, the reduced-motion variant removes transit, and the built surface passes rendered checks.

## Engagement types

| Type | Use when | Delivers |
| --- | --- | --- |
| New product | No interface exists yet | Design Brief, Direction memo, System spec, Critique report |
| Redesign | An interface exists and changes broadly | Design Brief with equity audit, scoped Direction memo, delta System spec, Critique report |
| Improve | An existing product needs targeted fixes and betterment without a direction change | Compressed Design Brief with expanded equity, Keep list, Fix list, Improve list, Escalation note when warranted, Critique report |
| Review-only | Assess without redesigning | Compressed Design Brief, Critique report |
| Single flow | One flow needs design or repair | Compressed Design Brief, flow guidance, Critique report |

## Update path

Edit files under ux-fit in the checkout. A junction install reflects edits immediately; no further step is required. A copied install requires a re-copy, with $source set as in the install step:

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.codex\skills\ux-fit"
Copy-Item -Recurse $source "$env:USERPROFILE\.codex\skills\ux-fit"
```

After any update, confirm the installed copy matches the repo source before relying on it.

## Validation

Run from the checkout root:

```powershell
python skills\ux-fit\scripts\audit_skill.py
```

Private books and source binaries stay outside the skill. Generic ignore patterns keep common ebook and local-work formats out of Git; the package audit rejects source formats or personal paths inside the distributable folder.

For a private source library, place source names, title fragments, and local path fragments one per line in `.private/publish-denylist.txt`. Git ignores that file. The style gate reads it when present, and the package audit checks every tracked text file against it without printing the matched term.
