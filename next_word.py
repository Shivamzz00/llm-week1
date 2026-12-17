import random
from collections import defaultdict, Counter

text = """
the analyst opened the dashboard and the analyst checked the data
the data showed the sales grew and the sales team smiled
the analyst wrote the query and the query returned the data
"""

words = text.split()

# count which word follows which word
follows = defaultdict(Counter)
for current, nxt in zip(words, words[1:]):
    follows[current][nxt] += 1

print("After 'the', these words appeared:")
for word, count in follows["the"].most_common():
    print(f"  {word}: {count}")

def generate(start, length=8):
    out = [start]
    for _ in range(length):
        options = follows.get(out[-1])
        if not options:
            break
        choices, weights = zip(*options.items())
        out.append(random.choices(choices, weights=weights)[0])
    return " ".join(out)

for _ in range(3):
    print(generate("the"))