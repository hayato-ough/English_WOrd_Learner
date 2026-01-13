import random

words = [
    "apple", "banana", "computer", "science", "language",
    "future", "education", "music", "guitar", "history"
]

def get_word():
    return random.choice(words)

# 実行例
for _ in range(5):
    print(get_word())
