import tiktoken

# cl100k_base is a practical general-purpose tokenizer. It is not the tokenizer
# used internally by the embedding model; it is used here for predictable chunk sizing.
ENCODING = tiktoken.get_encoding("cl100k_base")

def chunk_text(text, chunk_tokens=450, overlap_tokens=70):
    if overlap_tokens >= chunk_tokens:
        raise ValueError("overlap_tokens must be smaller than chunk_tokens")
    tokens = ENCODING.encode(text)
    chunks = []
    start = 0
    while start < len(tokens):
        end = min(start + chunk_tokens, len(tokens))
        piece = ENCODING.decode(tokens[start:end]).strip()
        if piece:
            chunks.append(piece)
        if end == len(tokens):
            break
        start = end - overlap_tokens
    return chunks
