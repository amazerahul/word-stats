# word-stats

A Python script that reports basic statistics for a text file:
total words, unique words, the 10 most common words and
average word length.

## Requirements
- Python 3.11+

## Setup
```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## Usage
```
python word_stats.py sample.txt
```

## Sample output
```
total words in the file: 383
total unique words in the file: 264
the top 10 common words in the file: [('the', 20), ('a', 12), ('of', 9), ('and', 8), ('their', 8), ('with', 5), ('to', 5), ('is', 5), ('its', 5), ('that', 4)]
Average length of words is: 5.7
```