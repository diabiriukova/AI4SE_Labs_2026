# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b (ANS: 5 × 0.4 = 2.0; OS: 9 × 0.33 = 2.97; total 4.97b, reported as 5b)
- Commentary: The network is a LangGraph state graph in `agentic_network.py` that loads a corpus, batches extraction through three ChatOpenAI-backed nodes, merges semantically, validates/assigns IDs, and reviews quality with a bounded feedback loop. Strengths include a clean separation of deterministic and agentic nodes, a well-structured single JSON+Markdown output with priority scale, source tracing, and a blacklist, and a configurable bounded feedback loop. No major gaps were found; all ANS and OS requirements are addressed by elements of the network.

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

### Evidence for each met requirement

- **ANS1** — `agentic_network.py:311-313` (`models` dict: extract/merge/review `ChatOpenAI`), `:320-327` (`extract`/`merge`/`review` wrappers), `:111-125`/`:_128-140`/`:_143-157` (`_extract_node`/`_merge_node`/`_review_node` call `model.invoke()` via `_invoke_with_retries` at `:102`) — three distinct LLM-invoking graph nodes.

- **ANS2** — `agentic_network.py:316-318` (`load_node` reads files), `:160-175` (`_assign_ids_and_validate`), `:178-182` (`_review_route`), `:65-79` (`load_documents`), `:206-291` (`_markdown_text`) — deterministic nodes with no LLM call.

- **ANS3** — `agentic_network.py:178-182` (`_review_route` conditional), `:342` (`add_conditional_edges("review_quality", ..., {"refine": "refine", "finalize": "finalize"})`), `:343` (`add_edge("refine", "merge_duplicates")` back edge) — review checks output and routes back to the merge node.

- **ANS4** — `agentic_network.py:60-62` (`NetworkConfig` defaults), `:310-314` (`build_graph` models dict) — three distinct models: `gpt-4o-mini`, `gpt-4.1-nano`, `gpt-5-nano`, all from the allowed list.

- **ANS5** — `agentic_network.py:22` (`from langgraph.graph import END, START, StateGraph`), `:329` (`StateGraph(NetworkState)`), `:330-336` (`add_node`), `:337-344` (`add_edge`), `:342` (`add_conditional_edges`), `:345` (`graph.compile()`).

- **OS1** — `agentic_network.py:189-203` (`_finalize_node` builds single `output` dict), `:294-305` (`write_outputs` writes one JSON + one Markdown), `:206-291` (`_markdown_text` renders a single structured document).

- **OS2** — `agentic_network.py:160-175` (`_assign_ids_and_validate` assigns deterministic `f"REQ-{number:03d}"` at `:169`).

- **OS3** — `agentic_network.py:130` (`_merge_node` prompt: "Semantically merge duplicate requirements, preserving all source_documents") — LLM node addresses merge of semantic duplicates.

- **OS4** — `agentic_network.py:118` (extraction prompt requires `source_documents`), `:130-135` (merge preserves `source_documents`), `:173` (`sorted(set(item["source_documents"]))`), `:247`/`:273` (Markdown renders `Source documents`).

- **OS5** — `agentic_network.py:117` (prompt requires `name` and `explanation (one paragraph)`), `:164-165` (validation requires non-empty `name` and `explanation`), `:235`/`:245` (Markdown renders name and explanation).

- **OS6** — `agentic_network.py:30-35` (`PRIORITY_DEFINITIONS` scale), `:118` (prompt requires priority), `:165` (validates priority against `PRIORITY_DEFINITIONS`), `:226-227`/`:239` (priority scale and per-requirement priority rendered).

- **OS7** — `agentic_network.py:145-148` (`_review_node` prompt: "Find contradictions, inconsistent terminology...") returns `terminology` and `issues`; `:157` returns terminology.

- **OS8** — `agentic_network.py:113-124` (batched extraction over every discovered document), `:146` (review checks missing source coverage), `:192-193` (unresolved findings retained in blacklist).

- **OS9** — `agentic_network.py:132-134` (merge returns `blacklist` with candidate/reason/source_documents), `:166` (invalid items blacklisted with reason), `:192` (unresolved added), `:251-275` (`_markdown_text` renders `## Blacklist` section).
