# Reproducing the Phase 88 comparison

Use full history and tags. The [inventory](inventory.py) records the main, Phase 87 receipt and dispatch trees, the result and barrier IDs, all benchmark records and the declaration counts. Compare its ordinary output to [the baseline](baseline.json). Supply a descendant as the candidate for a fourth column. The [reviewer map](reviewer_map.py) resolves each result and declaration at that commit. The default comparison is against main at the dispatch. Use the earlier receipt to isolate Phase 88.

~~~sh
python3 -I -B notes/phase88/Integration/inventory.py --candidate HEAD
python3 -I -B notes/phase88/Integration/reviewer_map.py HEAD combined
python3 -I -B notes/phase88/Integration/reviewer_map.py HEAD current --base 2edc117d8dc4717a6c3ce92d250bcc1c34efeb4d
python3 scripts/reader_schema.py fingerprint --check notes/phase88/Integration/baseline-blurbs.tsv --allow CC-79 CC-80
~~~

Only the scope and proof pointers of CC-79 and CC-80 change among earlier records. See [attribution](../PriorArt/README.md). Run the phase checkers in fresh directories from their absolute paths with python3 -I -B and with -O added. Compare stdout to each adjacent fixture. The joint stream uses expected_output.txt. The guarded checker's --reject-greedy control must fail. The registry preserves the separate paper and formal claims. The running review includes source commits through integration. The chronology links Phase 87 verification, with the next refresh responsible for the new receipt.

For the final pin and checks consult the verification record in the phase review directory. The [results](../Results.md) link each mathematical disposition.
