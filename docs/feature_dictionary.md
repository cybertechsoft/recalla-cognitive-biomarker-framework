# Feature Dictionary

All features are synthetic, on a 0–100 scale, where **higher means a healthier signal**. These are illustrative fields for the public preview and do not represent real measurements.

| Feature | Family | Description | Range | Higher Means |
|---|---|---|---|---|
| speech_pace_score | Speech | Synthetic speaking-pace signal | 0–100 | More consistent pace |
| pause_frequency_score | Speech | Synthetic pause-pattern signal | 0–100 | Fewer concerning pause changes |
| hesitation_score | Speech | Synthetic hesitation signal | 0–100 | Lower hesitation burden |
| response_timing_score | Speech | Synthetic response-timing signal | 0–100 | More consistent response timing |
| vocabulary_richness_score | Language | Synthetic vocabulary-variety signal | 0–100 | Richer, more varied vocabulary |
| language_coherence_score | Language | Synthetic coherence/structure signal | 0–100 | More coherent, structured language |
| repetition_score | Language | Synthetic repetition signal | 0–100 | Less unintended repetition |
| recall_consistency_score | Memory | Synthetic recall-consistency signal | 0–100 | More consistent recall over check-ins |
| missed_detail_score | Memory | Synthetic missed-detail signal | 0–100 | Fewer missed details |
| answer_stability_score | Memory | Synthetic answer-stability signal | 0–100 | More stable answers to repeated prompts |
| participation_score | Engagement | Synthetic participation signal | 0–100 | Higher participation |
| completion_score | Engagement | Synthetic completion signal | 0–100 | More complete check-ins |
| interaction_consistency_score | Engagement | Synthetic interaction-consistency signal | 0–100 | More consistent interaction |

## Family Composition

- **Speech** = mean of `speech_pace_score`, `pause_frequency_score`, `hesitation_score`, `response_timing_score`
- **Language** = mean of `vocabulary_richness_score`, `language_coherence_score`, `repetition_score`
- **Memory** = mean of `recall_consistency_score`, `missed_detail_score`, `answer_stability_score`
- **Engagement** = mean of `participation_score`, `completion_score`, `interaction_consistency_score`

## CARE Score Weights (illustrative, not clinically validated)

| Family | Weight |
|---|---|
| Speech | 25% |
| Language | 25% |
| Memory | 30% |
| Engagement | 20% |
