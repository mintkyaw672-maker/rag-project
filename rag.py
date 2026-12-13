from sentence_transformers import SentenceTransformer, util
from chunker import chunk_text
CHUNK_SIZE = 500
OVERLAP = 100

MODEL_NAME = "all-mpnet-base-v2"
model = SentenceTransformer(MODEL_NAME)

with open("data/scandal_in_bohemia.txt", encoding="utf-8") as f:
    text = f.read()
    text = " ".join(text.split())

chunks = chunk_text(text, CHUNK_SIZE, OVERLAP)
chunk_embeddings = model.encode(chunks)


def retrieve(question, top_k=3):
    q_embedding = model.encode(question)
    scores = util.cos_sim(q_embedding, chunk_embeddings)[0]
    top_ids = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:top_k]
    return [(i, chunks[i], scores[i].item()) for i in top_ids]


if __name__ == "__main__":
    questions = [
        "Who is the masked visitor who asks Holmes for help?",
        "Where does Irene Adler live?",
        "Where the photograph is hidden?"
    ]
        
    for question in questions:
        print(f"Question: {question}")
        for i, chunk, score in retrieve(question):
            print(f"Chunk {i + 1} ({score:.3f}): {chunk}\n")