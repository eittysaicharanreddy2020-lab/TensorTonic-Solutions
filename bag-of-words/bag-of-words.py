import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    count= np.zeros(len(vocab), dtype = int)
    word_index= {}

    for i, word in enumerate(vocab):
        word_index[word]= i
    for word in tokens:
        if word in word_index:
            count[word_index[word]]+=1

    return count 