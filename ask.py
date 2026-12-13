from dotenv import load_dotenv
import anthropic
from rag import retrieve

load_dotenv()
client = anthropic.Anthropic()


def answer(question, top_k=3):
    results = retrieve(question, top_k=top_k)
    context = "\n\n".join(f"[Chunk {i + 1}] {chunk}" for i, chunk, score in results)

    prompt = f"""Answer the question using only the context below.
            Cite the chunk numbers you used, like [Chunk 3].
            If the context does not contain the answer, reply exactly:
            "I can't answer this question from these documents."

    Context:
    {context}

    Question: {question}"""

    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


if __name__ == "__main__":
    print(answer("Who is the CEO of Tesla?"))