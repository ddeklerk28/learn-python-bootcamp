import re

text = "The quick brown fox jumps over the lazy dog."

# Search for a pattern
match = re.search("brown", text)

if match:
    start = match.start()
    end = match.end()

    print("Match found!")
    print(f"Start index: {match.start()}")
    print(f"End index: {match.end()}")

    print(text[start:end])

matches = re.findall("the", text, re.IGNORECASE)
print(matches)

replaced_text = re.sub("dog", "cat", text)
print(replaced_text)