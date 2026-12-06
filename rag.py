from sentence_transformers import SentenceTransformer, util
from chunker import chunk_text

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("note.txt", encoding="utf-8") as f:
    text = f.read()

chunks = chunk_text(text, 200, 40)
chunk_embeddings = model.encode(chunks)


def retrieve(question, top_k=3):
    q_embedding = model.encode(question)
    scores = util.cos_sim(q_embedding, chunk_embeddings)[0]
    top_ids = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]
    return [(i, chunks[i], scores[i].item()) for i in top_ids]


if __name__ == "__main__":
    for i, chunk, score in retrieve("Who is the CEO of Nvidia?"):
        print(f"Chunk {i + 1} ({score:.3f}): {chunk}\n")