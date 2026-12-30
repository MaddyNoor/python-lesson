"""Tokens and tokenizers: count text tokens with tiktoken.

Install project packages from the project root:
    python -m pip install -r requirements.txt

Run from the project root:
    python lessons/08_tokens_tiktoken.py
"""

import tiktoken


def show_token_count(text, encoding):
    """Text ko token IDs mein encode karke token count dikhata hai."""
    token_ids = encoding.encode(text)
    print("Text:", repr(text))
    print("Token IDs:", token_ids)
    print("Token count:", len(token_ids))
    print("Decode karke original text:", encoding.decode(token_ids))
    print()


def main():
    # Tokenizer text ko model ke vocabulary ke token IDs mein map karta hai.
    # Token word, word ka hissa, punctuation, ya whitespace ho sakta hai.
    # Is liye token count hamesha word count ke barabar nahi hota.
    model_name = "gpt-4o-mini"
    encoding = tiktoken.encoding_for_model(model_name)

    print("Model mapping:", model_name)
    print("Encoding:", encoding.name)
    print("\n=== Mukhtalif text ka token count ===")

    examples = [
        "Hello, how are you?",
        "Python mein tokenizer text ko tokens mein todta hai.",
        "print('Hello, world!')",
    ]

    for example in examples:
        show_token_count(example, encoding)

    print("Apna text likho; khaali Enter se lesson khatam hoga:")
    while True:
        user_text = input("> ")
        if not user_text:
            break
        show_token_count(user_text, encoding)


if __name__ == "__main__":
    main()
