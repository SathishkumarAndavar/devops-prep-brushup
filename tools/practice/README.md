# Interactive practice tools

## Interview drill

Open [interview-drill.html](interview-drill.html) in a browser for a fast retrieval-practice round. The **Guided path** moves from foundations and operations through platform topics, specialist areas, and leadership. Use **Previous scenario** to revisit a prompt, or switch to **Free practice · shuffle** when you want variety. A topic filter narrows either flow and starts at the first matching scenario.

Open **Browse all topics and question prompts** to see the question map at a glance. Search titles and scenarios, select any prompt to preview it, or open its study guide and original question folder. The drill contains 33 supplemental scenarios across 23 topic areas. AI/ML foundations, MLOps, LLM systems, RAG, vector databases, and agents/AIOps each have a separate topic filter and scenario. Topic cards on the root dashboard open the drill with that topic preselected.

For each prompt, answer aloud before starting the two-minute timer. **Reveal sample answer** opens a worked response where one is provided; **Reveal interviewer cues** shows the review checklist for other scenarios. The study-guide link opens the fuller topic explanation. Compare your response, score yourself from 1–4, then continue. The guided path loops after its final scenario; saved scores mark completed scenarios across both modes.

The drill runs locally in the browser with no server or external dependencies. Your completed-question scores are stored in that browser's local storage; they are not sent anywhere. Use **Clear saved progress** if you want to reset the local score history.

```mermaid
flowchart LR
    BROWSE[Browse topics and prompt titles] --> SELECT[Preview a question or open its guide]
    SELECT --> MODE{Choose practice flow}
    MODE -->|Guided| SEQUENCE[Follow topic sequence]
    MODE -->|Free practice| SHUFFLE[Shuffle scenarios]
    SEQUENCE --> TOPIC[Optional topic filter]
    SHUFFLE --> TOPIC
    TOPIC --> PROMPT[Answer aloud]
    PROMPT --> TIMER[Optional 2-minute timer]
    TIMER --> CUES[Reveal answer outline and open topic guide]
    CUES --> SCORE[Self-score and save locally]
    SCORE --> NEXT[Next scenario or review previous]
    NEXT --> PROMPT
```

The prompt set is a starting collection, not an exhaustive question bank. Use the linked [curated preparation guides](../read.html?path=guides/README.md) and [supplemental question sets](../read.html?path=archive/supplemental-practice/README.md) for deeper study.
