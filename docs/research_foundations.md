# Research Foundations

Recalla's biomarker families are grounded in an established, public body of
research on speech, language, and cognition. This document summarizes that
grounding at a conceptual level. Nothing here is Recalla IP; it is the
shared scientific context the framework builds on.

## Why voice?

Speech production draws on motor control, lexical retrieval, working
memory, and executive function simultaneously. Decades of research have
reported measurable differences in spontaneous speech associated with
cognitive decline — including changes in speech rate and pausing,
lexical richness, semantic coherence, and discourse structure. Reviews of
connected-speech analysis in dementia and mild cognitive impairment (e.g.,
Boschi et al., 2017, *Frontiers in Psychology*) catalogue these markers
across dozens of studies.

## Public research context per family

- **Speech (acoustic/temporal).** Pause frequency and duration, speech
  rate, hesitation phenomena, and response latency are among the most
  replicated temporal markers in the literature. Standardized acoustic
  feature sets such as eGeMAPS (Eyben et al., 2016, *IEEE Trans. Affective
  Computing*) provide reference definitions for prosodic and voice-quality
  measurement.
- **Language (lexical/semantic).** Lexical diversity (e.g., type–token
  measures), idea density, semantic coherence, and repetition have long
  been studied in connected speech; the Nun Study (Snowdon et al., 1996,
  *JAMA*) is a well-known early demonstration linking linguistic features
  to later cognitive outcomes.
- **Memory (recall over repeated sessions).** Story recall and prompted
  recall tasks are standard neuropsychological instruments; measuring
  recall consistency *across repeated sessions* extends this into the
  longitudinal setting that Recalla targets.
- **Engagement (behavioral adherence).** Participation, completion, and
  interaction consistency are behavioral signals specific to remote,
  repeated monitoring, and are increasingly discussed in the digital
  measure / decentralized-trial literature.

## Public benchmark context

Research corpora exist for speech-and-cognition work, most prominently
DementiaBank (the Pitt corpus, via TalkBank) and the ADReSS / ADReSSo
challenge datasets (Luz et al., 2020/2021, INTERSPEECH), which established
shared baselines for detecting Alzheimer's-related speech differences.

Two honest caveats shape how Recalla treats these resources:

1. **Different problem.** Public corpora are largely cross-sectional
   (case vs. control classification). Recalla's target is *within-person
   change over time* against a personal baseline — a longitudinal
   measurement problem, not a group classification problem.
2. **Licensing and scope.** These corpora carry research-use terms and
   demographic/task constraints. Recalla's roadmap treats them as
   *validation benchmarks where permitted* (see `validation_roadmap.md`),
   not as training data for a deployed product.

## What this repository intentionally does not contain

The literature above defines *what kinds of signals matter*. Recalla's
contribution — the specific check-in task protocol that elicits comparable
signals over time, the production feature definitions, the fitted scoring
parameters, and the accumulated longitudinal dataset — is proprietary and
excluded from this preview. See `whats_public_vs_private.md`.

## Positioning within this research context

Recalla is a monitoring and decision-support framework. Consistent with the
research consensus that no single speech marker is diagnostic, Recalla makes
no diagnostic claims; signals are longitudinal indicators intended for
human review with clinical context.
