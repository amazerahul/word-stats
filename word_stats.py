import sys
import os

path = sys.argv[1]
print(f"Entered file path: {path}")

try:
    with open(path, encoding = "utf-8") as f:
        total_words = str(f.readlines()).split(" ")
        unique_words = set(total_words)

        print(f"total words in the file: {len(total_words)}")
        print(f"total unique words in the file: {len(unique_words)}")
    # f.close()
except FileNotFoundError:
    print("No such file found. Please re-check the path shared.")

# print(os.getcwd())