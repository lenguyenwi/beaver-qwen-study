# BEAVER with Qwen | Text-to-SQL error analysis

How can a generated query run successfully and still give a business analyst the wrong answer?

In a single-question pilot on the BEAVER DW database, two methods returned incorrect values and two failed during execution. **None matched the reference result.** The identical scores hide two different problems.

## Pilot results

| Method | Execution match | Observation |
| --- | --- | --- |
| Few-shot | 0/1 | The query returned rows with incorrect values. |
| DIN-SQL | 0/1 | The corrected query used VAR. MariaDB returned error 1370. |
| DAIL-SQL | 0/1 | MariaDB treated VAR as a stored routine and returned error 1370. |
| ReFoRCE | 0/1 | The query selected by voting ran but returned incorrect values. |

The reference query used VARIANCE and ran successfully in all four pipelines. For the execution failures, the next test is to change only the function and compare the resulting values. For the other two queries, inspect the joins, filters and aggregation before changing the prompt.

## Experimental design

The December 1, 2026 pilot used question `dw_1582`, model identifier **qwen3.8-27b**, setting 0 and the same 15 tables selected by keyword overlap with metadata. This differs from BEAVER's embedding retrieval. DAIL-SQL used zero demonstrations and ReFoRCE used three votes. One question cannot establish a ranking or estimate benchmark accuracy.

In a separate database check, 9 of 10 reference queries ran on MariaDB. The remaining query failed on GROUPING. These checks measure database compatibility and do not count as model predictions.

## Why duplicates matter

In a separate MySQL test, removing DISTINCT increased the result from 18 to 97 rows while preserving every unique row. A set comparison missed the extra 79 rows. A comparison that counts occurrences detected them. A downstream report that counts rows could therefore overstate the total.

Run **python compare.py** with Python 3 to reproduce the comparison logic on synthetic rows. The example uses only the standard library. It does not rerun inference or implement the full BEAVER scorer.

## Contributions and sources

My work covers adapting the four pipelines to a shared Qwen endpoint, selecting a common table context, checking reference queries, testing duplicate handling and classifying errors. The benchmark and method implementations come from [BEAVER](https://github.com/beaverbench/beaver). See Chen et al., [BEAVER: An Enterprise Benchmark for Text-to-SQL](https://arxiv.org/abs/2409.02038).

This independent study publishes aggregate observations and a standalone demonstration. Obtain the [query](https://huggingface.co/datasets/beaverbench/beaver-query) and [table](https://huggingface.co/datasets/beaverbench/beaver-table) datasets from their respective MIT-labelled cards. No upstream source, database records, course materials or access configuration are bundled here.
