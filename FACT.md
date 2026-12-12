# Fact check: squad-v2

Claims: description, README lede, "What stands out", data counts, chart.

```sh
cat data/splits.csv
python3 - <<'PY'
import csv,collections
A=list(csv.DictReader(open('data/answers.csv'))); print(len(A), collections.Counter(a['answer_kind'] for a in A))
print(sorted(((int(a['questions']),a['title']) for a in csv.DictReader(open('data/articles.csv'))), reverse=True)[:3])
PY
```

Cross-check: counts in the paper's Table (arXiv 1806.03822) and directly from archive/*.json. Rebuild: `python3 scripts/build.py` (asserts hashes and every answer offset).
