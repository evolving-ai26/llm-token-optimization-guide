"""Compare token counts: wordy vs short prompts, and messy vs clean text."""
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # OpenAI tokenizer; other models differ
PRICE_PER_M = 2.50  # example USD per 1M input tokens. Use your model's price.

PAIRS = {
    "Wordy prompt": (
        "Hello! I hope you are doing well. Could you please help me by writing "
        "a summary of the article below in a few sentences?",
        "Summarize this article in 3 sentences.",
    ),
    "Messy text": (
        "Acme Corp - Confidential\n\n\nName:        Asha\nRole:        Engineer\n\n\n"
        "Acme Corp - Confidential\nPage 3 of 10\n\n\n",
        "Name: Asha\nRole: Engineer",
    ),
}


def count(text):
    return len(enc.encode(text))


for name, (before, after) in PAIRS.items():
    a, b = count(before), count(after)
    print(f"{name}: {a} -> {b} tokens ({100 * (a - b) / a:.0f}% less)")
    print(f"  saves about ${(a - b) * PRICE_PER_M:.2f} per 1M calls")
