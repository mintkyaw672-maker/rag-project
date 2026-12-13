from statistics import median
from rag import chunks, retrieve, CHUNK_SIZE, OVERLAP, MODEL_NAME
from questions import questions

ranks = []
for q, label, phrase, ref in questions:
    if label != "answerable":
        continue
    ranked = retrieve(q, top_k=len(chunks))
    rank = next((r + 1 for r, (_, c, _) in enumerate(ranked) if phrase.lower() in c.lower()), None)
    ranks.append(rank if rank is not None else len(chunks) + 1)

print(f"chunk={CHUNK_SIZE}, overlap={OVERLAP}, chunks={len(chunks)}, model={MODEL_NAME}")
for k in (1, 3, 5, 10, 20):
    print(f"hit@{k}: {sum(r <= k for r in ranks)}/{len(ranks)}")
print("median rank:", median(ranks))