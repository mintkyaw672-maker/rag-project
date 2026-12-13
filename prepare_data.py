with open("data/sherlock_full.txt", encoding="utf-8") as f:
    raw = f.read()

start = raw.index("*** START OF")
start = raw.index("\n", start)          # move to the end of that line
end = raw.index("*** END OF")
book = raw[start:end]

story_start = book.rfind("A SCANDAL IN BOHEMIA")
story_end = book.find("THE RED-HEADED LEAGUE", story_start)
story = book[story_start:story_end]
story = story.rstrip()
if story.endswith("II."):
    story = story[:-3].rstrip()

story = story.replace("_", "")

print(len(story))
print(story[:200])
print("....")
print(story[-200:])

with open("data/scandal_in_bohemia.txt", "w", encoding="utf-8") as f:
    f.write(story)