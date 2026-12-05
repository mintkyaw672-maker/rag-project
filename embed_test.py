from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "The A3 robot is useless for reception work.",
    "The C5 robot is not suitable for warehouse.",
    "I wish I win a better prize in lottery.",
    "The A3 robot is great for reception work.",
]

embeddings = model.encode(sentences)
print(embeddings.shape)

score_same = util.cos_sim(embeddings[0], embeddings[1])
score_diff = util.cos_sim(embeddings[0], embeddings[2])
print("A3 vs C5", score_same.item())
print("A3 vs lottery", score_diff.item())
