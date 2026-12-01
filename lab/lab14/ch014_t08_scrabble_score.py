score = {"a": 1, "c": 3, "b": 3, "e": 1, "d": 2, "g": 2,
         "f": 4, "i": 1, "h": 4, "k": 5, "j": 8, "m": 3,
         "l": 1, "o": 1, "n": 1, "q": 10, "p": 3, "s": 1,
         "r": 1, "u": 1, "t": 1, "w": 4, "v": 4, "y": 4,
         "x": 8, "z": 10}

score = {
    "a":1, "b":3, "c":3, "d":2, "e":1,
    "f":4, "g":2, "h":4, "i":1, "j":8,
    "k":5, "l":1, "m":3, "n":1, "o":1,
    "p":3, "q":10, "r":1, "s":1, "t":1,
    "u":1, "v":4, "w":4, "x":8, "y":4,
    "z":10
}

def scrabble_score(word):
    total = 0

    for ch in word.lower():
        total += score[ch]

    return total