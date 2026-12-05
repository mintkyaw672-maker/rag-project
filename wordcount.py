with open("note.txt", encoding="utf-8") as f:
    text = f.read()

print(text)
word_count = len(text.split())
print(f"Word count: {word_count}")

counts = {}
words = text.lower().split()
for word in words:
    # if the word is already in the dictionary, increment its count
    # otherwise, set it to 1
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1
        
words = text.lower().split()
top = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:5]
for word, count in top:
    print(word, count)

