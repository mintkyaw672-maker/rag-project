from rag import retrieve

TOP_K = 25

# (question, label, expected_phrase)
from questions import questions

hits = 0
total = 0

for q, label, phrase, ref in questions:
    if label != "answerable":
        continue
    results = retrieve(q, top_k=TOP_K)
    hit = any(phrase.lower() in chunk.lower() for _, chunk, _ in results)
    total += 1
    hits += hit
    print("HIT " if hit else "MISS", q)

print(f"Retrieval hit rate: {hits}/{total}")