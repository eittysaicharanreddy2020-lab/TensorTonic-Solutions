def word_count_dict(sentences: list) -> dict:
    """
    Returns a dictionary of token counts.
    """
    res={}
    count=0
    for sub in sentences:
        for word in sub:
           if word not in res:
               res[word]=1
           else:
               res[word]+=1
    return res
                