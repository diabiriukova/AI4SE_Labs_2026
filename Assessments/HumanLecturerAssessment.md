# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: in ICIO you went an extra step and added an example

## Task 2
- Awarded: 0.5b
- Commentary: nice report, but the visualisation is missing

## Task 3
- Awarded: 1b
- Commentary: very nice choice, to determine the cases where your approach returns a default rather than a proper output

## Task 4
- Awarded: 2b
- Commentary: nice use of statistical tests; my usual approach is to test normality of data samples first, based on that use either parametetric or non-parametric test for significance of difference (here used non-parametric right away)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: "Processing summary" at the end of the output document is a nice addition; retrying LLM API calls is a great improvement of standard implementations; I believe your feedback loop does not actually pass the identified issues further; was priority_justification later dropped as a feature? it was not required, but would have been nice
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: cool that you start by identifying, classifying and infering (non-functional) requirements; very detailed, discussion with careful approach towards assumptions, very nice

## Task 2
- Awarded: 1.5b
- Commentary: repeated revisions od ADR are great to see; ADR itself is very good, it even explicitly states reasoning behind the decision - an important detail that many missed; I appreciate the subtle detail in status: 'Proposed' - many marked it as 'Accepted', when this is just a first draft that would be discussed with the development team

## Task 3
- Awarded: 2b
- Commentary: the comparison report is very good; great that you were able to observe improvements, the shortcomings such as caution loss could be amended by refining the skill; pity that you did not observe improvement in time - it should ideally spare you of explaning a lot of things to the LLM, but maybe you used the extra time to discuss the proposed architectures and the decision to more depth?; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI git commands are the reasonable option here; nice that you went an extra mile to assess and validate the repository

## Task 2
- Awarded: 0.5b
- Commentary: it would be prefered if code structure (AST-based parsing) was also accounted for here; it is good that your chunks overlap to avoid context-based information loss; I would like to highlight that you explicitly deal with uneven chunk size - as long as your embedder produces same-length embeddings for different-length input texts (they mostly do), your strategy here is fine

## Task 3
- Awarded: 2b
- Commentary: usage of an embedder model, regardless of its size, and vector database! are great options here, exactly what was hoped for; there are code-oriented embedders too, but usually larger and maybe difficult to run on some devices; if dealing with vector databases in the future, consider ChromaDB alternatives to choose the one that works the best for your use case (be it ChromaDB or another one)

## Task 4
- Awarded: 0.5b
- Commentary: cosine similarity is default and usually also the best for vector similarity, so nice choice; I appreciate the remarks about limitations - e.g. single collection of vectors

## Task 5
- Awarded: 1b
- Commentary: nice that you employ AST here; it is allright that some tests fail - our purpose was to try a technique, not to build a perfect solution for the task

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: task 2 - in general, skill does not match this feature 'write /init as your user prompt', skill is loaded by the agent autonomously, for GitHub Copilot, a fitting alternative would be .github\prompts\<<xxx>>.prompt.md, but I have seen this not work for some students (a different Copilot version, maybe), so it's okay

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
