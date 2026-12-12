Can a machine tell when a question has no answer? SQuAD 2.0 tests exactly that: about 140,000 questions written by crowdworkers about 20,000 paragraphs from Wikipedia, where about a third are written to look answerable but have no answer in the text. A model must either point to the span of the paragraph that answers the question or say there is none. Released by Stanford in 2018, it became one of the standard benchmarks for machine reading. This dataset has it as linked CSV tables, with every answer's exact position in its paragraph and the original training and development sets.

## What stands out

- **A third of training questions have no answer, and half of development ones.** The training set has 130,000 questions on 442 articles, 43,000 of them unanswerable; the development set has 12,000 on 35 articles, split almost evenly.
- **Almost every unanswerable question comes with a decoy.** Crowdworkers wrote them about the same paragraph, often reusing its words, and marked a plausible-looking but wrong span. "Who gave their name to Normandy in the 1000's and 1100's" points at "Normans", but the passage says that happened in the 10th and 11th centuries.
- **Queen Victoria gets the most questions** (883), then New York City (817) and American Idol (790).

## Data

- `data/questions.csv`: one row per question (142,192), with its split, article and paragraph, and whether it is unanswerable.
- `data/answers.csv`: one row per answer span (156,551): 107,123 correct answers and 49,428 plausible wrong answers for the unanswerable questions, each with its character offset. Answerable training questions have one answer; answerable development questions have one to six, from different crowdworkers, so answers repeat.
- `data/paragraphs.csv`: the 20,239 Wikipedia paragraphs the questions are about, exactly as in the source.
- `data/articles.csv` and `data/splits.csv`: counts by article and by split.

Join `answers.question_id` to `questions.id`, and questions to paragraphs on `split`, `article_index` and `paragraph_index`. For every row, `context[answer_start : answer_start + len(text)]` is the answer text (character offsets, from 0).

## Caveats

- **Keep the splits as they are.** Training and development sets are split by article; mixing questions at random leaks paragraphs between them. The official test set is withheld by its authors; the development set is not a test set.
- **Plausible answers are wrong on purpose.** Do not use `answer_kind = plausible` rows as labels.
- **Wikipedia text from around 2016, unchanged.** Passages can be out of date, and the source records no revision dates.
- **Do not clean the text.** Changing whitespace or Unicode breaks the offsets.

## Source and licence

Pranav Rajpurkar, Robin Jia and Percy Liang, [SQuAD 2.0](https://rajpurkar.github.io/SQuAD-explorer/), Stanford University; paper: [Know What You Don't Know: Unanswerable Questions for SQuAD](https://arxiv.org/abs/1806.03822) (ACL 2018). From the official files `train-v2.0.json` and `dev-v2.0.json` (version `v2.0`), retrieved 12 December 2026 and archived in `archive/`.

Licence: [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The SQuAD site: "Download a copy of the dataset (distributed under the CC BY-SA 4.0 license)". If you share an adapted version, it must carry the same licence. The paragraphs are from Wikipedia (CC BY-SA); the article titles are in `paragraphs.title`.

Changes made here: JSON converted to linked CSV tables, and counts by article and split computed. Text and offsets are unchanged. The authors have not reviewed this version.

## Upkeep

Frozen snapshot of the 2018 release, retrieved 12 December 2026. `scripts/build.py` rebuilds every CSV from the archived JSON and checks every answer offset.
