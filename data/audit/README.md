# Day 1 dataset audit

Run notebooks 01 and 02 or run `python notebooks/prepare_data.py` from the project root.
Source hashes are in sources.csv. Sample IDs encode zero-based original CSV row positions.
The original text and labels remain in Dataset/. No label was reassigned.

| Input | Original | Retained | Grouped components |
|---|---:|---:|---:|
| News | 3,000 | 2,999 | 2,793 |
| Stance | 1,997 | 1,988 | 526 |
| Prediction only | 975 | 975 | n/a |

Normalized text uses Unicode NFKC, Persian yeh and kaf, and collapsed whitespace.
Comparison keys also treat zero-width non-joiners as spaces. The repair log records
41 labeled and 14 unlabeled embedded headlines separated by & or content:, plus
50 labeled and 11 unlabeled Headline: prefixes removed. Three unlabeled rows match
labeled bodies. No test labels were inferred. Short or incomplete text was retained.

## Exact inputs and annotation disagreements

The rows files give every original row's disposition. News had nine repeated body
groups (19 rows). Stance had ten (20 rows). Keep the earliest instance of each
same-label full input, removing one news copy and seven stance copies.
Exclude both stance-00668 and stance-01437 because the same normalized claim and
body have Discuss and Agree annotations. Keep fake_news-00628 and fake_news-00747
in one group. Their shared body describes a planned meeting, but the headlines
differ and the true/false discrepancy remains unresolved. Neither verdict was verified.

## Shared passages

Candidate files cover all nonidentical normalized body pairs with cosine at least
0.85 using character 4–5 gram TF-IDF fitted separately to each full labeled corpus
before exclusions. These features serve only the audit. The new reproducible news
count is 930 pairs across 244 rows. It supersedes the preliminary manuscript count
of 819 across 241 for this procedure. The original scan settings could not be recovered.

For each candidate, divide the number of shared distinct word trigrams by the smaller
trigram set size. At containment of at least 0.50, group conservatively without merging
texts or changing labels. This exploratory rule was chosen after inspecting the data.
All 930 news pairs and 182 of 185 stance pairs qualify. Three false matches among
stance-00051, stance-01831 and stance-01960 arose from repeated hyphen separators
in unrelated articles on plants, prayer and historical documents. Reject those links.
Opposing labels on different inputs are flagged, not automatically treated as errors.
For example, stance-00040 and stance-00576 differ in an ending relevant to the claim.

This is a rule-based review with targeted inspection of clusters, boundary cases and
conflicts. Individual semantic adjudication of every pair is incomplete. Templates can
join different stories, and paraphrases below the threshold can remain undetected.
Connected components combine accepted links, exact bodies and, for stance, exact claims
before exclusions. Both protocols use the same retained rows. Notebook 03 creates folds.

## Analysis population

News has 1,688 true and 1,311 false labels. Stance has 136 Agree, 206 Disagree,
1,060 Discuss and 586 Unrelated. Across 532 claims, 436 contribute 1,697 different-label
pairs after cleaning. Only 17 claims contribute the 22 Agree–Disagree pairs.
These are dataset counts, not model performance.
