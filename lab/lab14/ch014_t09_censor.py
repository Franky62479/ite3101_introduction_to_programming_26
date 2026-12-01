def censor(text, word):
    result = []
    
    for w in text.split():
        if w == word:
            result.append("*" * len(word))
        else:
            result.append(w)
    
    return " ".join(result)