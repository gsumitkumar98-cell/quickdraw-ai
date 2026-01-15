def match_guess(guess: str, words: list) -> bool:
    return guess.lower().strip() in [w.lower().strip() for w in words]
