import sys
import os
from collections import Counter

path = sys.argv[1]
print(f"Entered file path: {path}")

try:
    with open(path, encoding = "utf-8") as f:
        total_words = str(f.readlines()).split(" ")
        unique_words = set(total_words)
        # common_words = {x: total_words.count(x) for x in unique_words if x in total_words}
        words_freq = Counter(total_words)
        most_common_words = words_freq.most_common(10)

        print(f"total words in the file: {len(total_words)}")
        print(f"total unique words in the file: {len(unique_words)}")
        print(f"the top 10 common words in the file: {most_common_words}")
    # f.close()
except FileNotFoundError:
    print("No such file found. Please re-check the path shared.")

# print(os.getcwd())