# Agents and AIOps: core interview question

## Q325. When is a deterministic workflow safer than an autonomous agent?

**Answer**

Use a deterministic workflow when the steps and decision rules are known, especially for privileged or irreversible operations. An agent can help when input is variable and bounded tool selection adds value, but it should receive only scoped tools, validate arguments, respect authorization outside the model, require approval for consequential actions, and emit an auditable trace. Measure task success and unsafe-action rate.

**Reference:** [OpenAI Agents guide](https://developers.openai.com/api/docs/guides/agents).
