def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    res=[word for word in tokens if word not in stopwords]

    
    return res
    

    
        