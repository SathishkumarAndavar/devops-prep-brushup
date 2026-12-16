# Interactive practice tools

## Interview drill

Open [interview-drill.html](interview-drill.html) in a browser for a fast retrieval-practice round. Choose a topic, answer the scenario aloud, reveal follow-up cues, then self-score the answer from 1–4.

The drill runs locally in the browser with no server or external dependencies. Your completed-question scores are stored in that browser's local storage; they are not sent anywhere. Use **Clear saved progress** if you want to reset the local score history.

```mermaid
flowchart LR
    TOPIC[Choose a topic] --> PROMPT[Answer a scenario aloud]
    PROMPT --> TIMER[Use the 2-minute timer]
    TIMER --> CUES[Reveal interviewer cues]
    CUES --> SCORE[Self-score and save locally]
    SCORE --> NEXT[Try another scenario]
    NEXT --> PROMPT
```

The prompt set is a starting collection, not an exhaustive question bank. Use the linked [curated preparation guides](../preparation/README.md) and [supplemental question sets](../supplemental-practice/README.md) for deeper study.
