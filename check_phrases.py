from questions import questions

with open("data/scandal_in_bohemia.txt", encoding="utf-8") as f:
    story = " ".join(f.read().split()).lower()

for q, label, phrase, ref in questions:
    if phrase:
        print(story.count(phrase.lower()), phrase)