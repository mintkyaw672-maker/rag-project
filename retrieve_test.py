from sentence_transformers import SentenceTransformer, util
from chunker import chunk_text

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("note.txt", encoding="utf-8") as f:
    text = f.read()

chunks = chunk_text(text, 200, 40)
chunk_embeddings = model.encode(chunks)

print(len(chunks), chunk_embeddings.shape)

questions = [
    "What did Trump say about Huang's mistake?",
    "How many times did Huang say he did not recall?",
    "What is the capital of France?",
]

for q in questions:
    q_embedding = model.encode(q)
    scores = util.cos_sim(q_embedding, chunk_embeddings)[0]
    top_ids = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:3]

    print("=" * 60)
    print("QUESTION:", q)
    for i in top_ids:
        print(f"Chunk {i + 1} (score {scores[i].item():.3f}):")
        print(chunks[i])
        print()