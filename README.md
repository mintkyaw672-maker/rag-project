# Small RAG pipeline with an evaluation

A small retrieval-augmented generation (RAG) tool, built in Python as a learning project. It answers questions about a short story, cites the passages it used, and refuses when the answer isn't in the text. I also built an evaluation to measure where it works and where it fails.

## What it does
1. Splits a document into overlapping chunks
2. Embeds each chunk with a sentence-transformers model
3. Retrieves the most similar chunks for a question
4. Asks Claude to answer only from those chunks, cite chunk numbers, and reply "I can't answer this question from these documents." if the answer isn't there

## Main findings
(see `eval_notes.md` for the full tables)
- Retrieving more chunks roughly doubled correct answers (4 to 8 of 15) and halved false refusals, at the cost of one or two wrong answers.
- Across all four settings, the tool refused all 10 questions that the text cannot answer, including deliberate traps.
- Embedding similarity reflects topic, not whether a passage answers the question, and retrieval remained the main limit.

## Setup
Tested on Python 3.15.2 on Windows.

    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt

Copy `.env.example` to `.env` and add your Anthropic API key. Never commit `.env`. API calls are billed separately from any Claude chat plan.

## Usage
    py ask.py            # ask questions about the story
    py evaluate.py       # run all 25 test questions, writes a CSV
    py rank_report.py    # retrieval rank statistics

Settings (chunk size, overlap, embedding model) are at the top of `rag.py`, and `TOP_K` is at the top of `evaluate.py`.

## Files
- `chunker.py`: splits text into overlapping chunks
- `rag.py`: embeds chunks and retrieves the top matches
- `ask.py`: builds the prompt and calls the Claude API
- `questions.py`: 25 test questions with reference answers
- `evaluate.py`, `eval_retrieval.py`, `rank_report.py`, `check_phrases.py`: evaluation scripts
- `prepare_data.py`: extracts the story from the Project Gutenberg text
- `results/`: raw results for the k sweep
- `eval_notes.md`: methods, results and limitations

## Data
"A Scandal in Bohemia" by Arthur Conan Doyle, from *The Adventures of Sherlock Holmes* (Project Gutenberg ebook #1661). Public domain. The extracted story is in `data/`.

## Limitations
One short story, 25 questions, a single person marking, and no repeated runs. See `eval_notes.md`.