"""Builds relational CSVs from the SQuAD 2.0 JSON in archive/. Python 3, no dependencies.
python3 scripts/build.py

Keeps exact text and character offsets (no whitespace or Unicode normalisation), every
answer in its original order (duplicates included), and the original train/dev split.
"""
import csv, hashlib, json

SOURCES = {
    'train': ('archive/train-v2.0.json', '68dcfbb971bd3e96d5b46c7177b16c1a4e7d4bdef19fb204502738552dede002'),
    'dev': ('archive/dev-v2.0.json', '80a5225e94905956a6446d296ca1093975c4d3b3260f1d6c8f68bc2ab77182d8'),
}

articles, paragraphs, questions, answers, splits = [], [], [], [], []
for split, (path, sha) in SOURCES.items():
    raw = open(path, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == sha, path
    doc = json.loads(raw)
    assert doc['version'] == 'v2.0'
    s = {'split': split, 'split_name': {'train': 'Training set', 'dev': 'Development set'}[split], 'articles': 0, 'paragraphs': 0, 'questions': 0, 'answerable': 0, 'unanswerable': 0}
    for ai, art in enumerate(doc['data']):
        a = {'split': split, 'article_index': ai, 'title': art['title'], 'paragraphs': 0, 'questions': 0, 'unanswerable': 0}
        for pi, para in enumerate(art['paragraphs']):
            ctx = para['context']
            paragraphs.append({'split': split, 'article_index': ai, 'paragraph_index': pi, 'title': art['title'], 'context': ctx})
            a['paragraphs'] += 1
            for qa in para['qas']:
                imp = bool(qa['is_impossible'])
                assert imp == (len(qa['answers']) == 0), qa['id']
                questions.append({'id': qa['id'], 'split': split, 'article_index': ai, 'paragraph_index': pi,
                                  'question': qa['question'], 'is_impossible': 'true' if imp else 'false'})
                a['questions'] += 1
                a['unanswerable'] += imp
                for kind, key in (('answer', 'answers'), ('plausible', 'plausible_answers')):
                    for i, ans in enumerate(qa.get(key, [])):
                        start, text = ans['answer_start'], ans['text']
                        if kind == 'answer':
                            assert ctx[start:start + len(text)] == text, (qa['id'], i)
                        answers.append({'question_id': qa['id'], 'answer_kind': kind, 'answer_index': i,
                                        'answer_start': start, 'text': text})
        articles.append(a)
        for k in ('paragraphs', 'questions', 'unanswerable'):
            s[k] += a[k]
        s['articles'] += 1
    s['answerable'] = s['questions'] - s['unanswerable']
    s['unanswerable_percent'] = round(100 * s['unanswerable'] / s['questions'], 1)
    splits.append(s)

ids = [q['id'] for q in questions]
assert len(ids) == len(set(ids)), 'duplicate question id'


def write(path, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


write('data/splits.csv', splits)
write('data/articles.csv', articles)
write('data/paragraphs.csv', paragraphs)
write('data/questions.csv', questions)
write('data/answers.csv', answers)
print(splits)
print(f'articles {len(articles)}, paragraphs {len(paragraphs)}, questions {len(questions)}, answers {len(answers)}')
