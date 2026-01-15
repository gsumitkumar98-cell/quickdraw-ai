import random

WORD_BANK = [
  "circle",
  "square",
  "triangle",
  "star",
  "heart",
  "smiley face",
  "eye",
  "arrow",
  "light bulb",
  "cloud",
  "sun",
  "moon",
  "tree",
  "leaf",
  "flower",
  "house",
  "cup",
  "clock",
  "key",
  "umbrella",
  "fish",
  "bird",
  "snake",
  "duck",
  "turtle",
  "apple",
  "banana",
  "flag",
  "hat",
  "shoe"
]

def generate_wordlist(temperature=0.7):
    count = int(len(WORD_BANK) * temperature)
    count = max(4, min(count, len(WORD_BANK)))
    return random.sample(WORD_BANK, count)
