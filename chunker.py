def chunk_text(text, chunk_size, overlap):
    chunks = []
    # loop over start positions, step = chunk_size - overlap
    # slice text[start : start + chunk_size] and add it to chunks
    for start in range(0, len(text), chunk_size - overlap):
        chunk = text[start : start + chunk_size]
        chunks.append(chunk)
    return chunks

if __name__ == "__main__":

    with open("note.txt", encoding="utf-8") as f:
        main_text = f.read()
        chunks = chunk_text(main_text, 200, 40)

        print("Text length:", len(main_text))
        print("Number of chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        print(f"--- Chunk {i + 1} ({len(chunk)} characters) ---")
        print(chunk)