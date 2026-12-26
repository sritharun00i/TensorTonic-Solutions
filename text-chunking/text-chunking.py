def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    # Write code here
    l = len(tokens)
    start, end = 0, 0
    res = []
    while start < l and end < l:
        end = start + chunk_size
        if end >= l:
            res.append(tokens[start:l])
        else:
            res.append(tokens[start:end])
        start += chunk_size - overlap
    return res
        
        
        
        