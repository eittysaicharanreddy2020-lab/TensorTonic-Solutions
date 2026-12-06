def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """


    
    return     [word for word in tokens if word not in stopwords]
    

    
        