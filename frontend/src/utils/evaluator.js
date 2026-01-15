export function isCorrectGuess(guess, word) {
  if (!guess || !word) return false;
  return guess.toLowerCase().trim() === word.toLowerCase().trim();
}
