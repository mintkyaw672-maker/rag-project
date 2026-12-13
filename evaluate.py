import csv
import time
from rag import retrieve, CHUNK_SIZE, OVERLAP, MODEL_NAME
from ask import answer
from questions import questions

TOP_K = 25
REFUSAL = "I can't answer this question from these documents."

stamp = time.strftime("%H%M")
out_name = f"results_{MODEL_NAME}_{CHUNK_SIZE}_{OVERLAP}_k{TOP_K}_{stamp}.csv"
print(f"model={MODEL_NAME}, chunk={CHUNK_SIZE}, overlap={OVERLAP}, top_k={TOP_K}")
print("writing to", out_name, flush=True)

with open(out_name, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["question", "label", "top_score", "phrase_in_context",
                     "refused", "answer", "reference", "correct"])
    for n, (q, label, phrase, ref) in enumerate(questions, start=1):
        results = retrieve(q, top_k=TOP_K)
        top_score = results[0][2]
        phrase_in_context = bool(phrase) and any(
            phrase.lower() in c.lower() for _, c, _ in results
        )
        reply = answer(q, top_k=TOP_K)
        refused = reply.strip() == REFUSAL
        writer.writerow([q, label, round(top_score, 3), phrase_in_context,
                         refused, reply, ref, ""])
        f.flush()
        print(f"{n}/{len(questions)} in_context={phrase_in_context} refused={refused}  {q}", flush=True)

print("Done.")