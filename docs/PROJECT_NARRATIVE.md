# Project Narrative

## Why this exists

Most AI tutorials hide the iteration loop behind large frameworks and too much theory.
This project makes the iteration loop explicit and fast:

- prompt edit
- execute immediately
- inspect measurable output
- decide next change

## Problem being trained

Developing production AI systems requires two habits:

1. **fast experimentation**
2. **strict validation**

The notebook is intentionally split into two tracks that map to those habits.

## Track A: loop speed

Track A trains execution and feedback speed using:

- editable prompts
- low-friction reruns
- sync and streaming modes
- latency visibility

## Track B: typed correctness

Track B trains correctness under constraints:

- structured outputs
- strict slug/url schema validation
- rejection of out-of-inventory results

## End state

After completing this lab repeatedly, the user should be able to:

- build a clean PydanticAI loop from memory
- tune prompts through measurable iteration
- enforce typed outputs before integrating into app logic
- implement a thin API wrapper over the same routing logic
