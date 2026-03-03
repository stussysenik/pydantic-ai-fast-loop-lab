# Learning Workflow

## Session Loop (15-30 min)

1. pick one outcome metric (latency, relevance, validity)
2. change one variable only
3. run 3 times and compare
4. keep or revert
5. document what changed and why

## Recommended Progression

1. stabilize sync loop output quality
2. optimize streaming first-token latency
3. enforce strict structured output in router track
4. add endpoint-level implementation (`/r/{slug}`) in a service layer

## Practice Constraints

- do not change more than one prompt/config variable per run
- keep a short run log (input, output, latency)
- reject outputs that fail schema or inventory checks
