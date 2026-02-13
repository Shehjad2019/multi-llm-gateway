import tiktoken


def count_tokens(text: str, model: str = "gpt-3.5-turbo") -> int:
    """Estimate token count for the given text."""
    try:
        enc = tiktoken.encoding_for_model(model)
    except KeyError:
        enc = tiktoken.get_encoding("cl100k_base")
    return len(enc.encode(text))
