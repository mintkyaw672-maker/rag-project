# Evaluation notes

## Setup
- Document: "A Scandal in Bohemia" by Arthur Conan Doyle (public domain, Project Gutenberg #1661), about 46,500 characters
- Pipeline: split into overlapping chunks, embed, retrieve the top-k by cosine similarity, then ask Claude (`claude-haiku-5-5`) to answer only from those chunks, cite chunk numbers, and refuse if the answer isn't there
- Test set (`questions.py`): 25 questions: 15 answerable, 6 on-topic but unanswerable, 4 unrelated
- Marking: by hand against reference answers, one marker. Treat differences of one or two answers as noise.
- "Key phrase in context": a short phrase containing the answer appears in the retrieved chunks. This is a proxy for whether retrieval found the passage.

## 1. Chunk size (retrieval only, all-MiniLM-L6-v2, 15 answerable questions)

| Chunk / overlap | Chunks | hit@1 | hit@3 | hit@5 | hit@10 | hit@20 | Median rank |
|---|---|---|---|---|---|---|---|
| 200 / 40 | 289 | 2 | 2 | 2 | 3 | 6 | 29 |
| 350 / 70 | 165 | 1 | 3 | 4 | 5 | 7 | 21 |
| 500 / 100 | 116 | 2 | 2 | 3 | 4 | 7 | 23 |
| 800 / 160 | 73 | 1 | 3 | 4 | 6 | 7 | 22 |

Chunk size made little difference: all settings are within one or two questions of each other.

## 2. Number of retrieved chunks (all-mpnet-base-v2, chunk 500 / overlap 100)

| k | Key phrase in context | Correct | Partly correct | Wrong | Refused |
|---|---|---|---|---|---|
| 3 | 3 | 4 | 1 | 0 | 10 |
| 8 | 4 | 5 | 1 | 0 | 9 |
| 15 | 5 | 5 | 2 | 2 | 6 |
| 25 | 7 | 8 | 1 | 1 | 5 |

All 10 unanswerable and unrelated questions were refused at every k (one k=8 reply refused and then added an explanation).

## Findings
- Retrieving more chunks doubled correct answers (4 to 8) and halved refusals of answerable questions (10 to 5).
- The cost was a few wrong answers at higher k. Two causes: the right passage was missing, so the model answered from an incomplete one, or a similar passage was retrieved instead (the clergyman disguise instead of the groom disguise).
- Similarity scores measure topic, not whether a passage answers the question. On-topic unanswerable questions scored as high as answerable ones, so no score cutoff separates them. Only unrelated questions (scores below about 0.2) were separable that way.
- Some passages were cut off at chunk edges (the King's fiancée's surname), and the model said so instead of guessing.
- Retrieval remains the main limit: even at k=25 (about a fifth of the story), the key phrase was in context for only 7 of 15 questions.

## Limitations
- One short story, 25 questions, one marker, no repeated runs (model replies vary between runs)
- The key-phrase check is only a proxy, and the chunk-size sweep used a different embedding model from the k sweep

## Future work
- Include neighbouring chunks when one is retrieved
- Hybrid keyword and embedding search
- Reranking
- Repeat runs to measure variation, and test on research-governance documents