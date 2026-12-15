# LLM Token Optimization Guide

Why your AI bill is bigger than it should be, and how to shrink it.
Written by a learner, for learners. Corrections are welcome.

## What's in this repo
| File | What it does |
|---|---|
| `count_tokens_demo.py` | Counts tokens: wordy vs short prompt, messy vs clean text |
| `requirements.txt` | The one package needed: `tiktoken` |

## Quick start
```bash
pip install -r requirements.txt
python count_tokens_demo.py
```

## 1. What is a model, and which one should I use?
A model is the AI engine that reads your tokens and writes the reply.
Bigger is not always better: bigger models are usually slower and pricier.

| Tier | Good for | Example (Claude) |
|---|---|---|
| Small and fast | Classify, extract fields, tag, simple rewrite | Haiku |
| Mid-size | Summaries, Q&A, drafting, everyday coding | Sonnet |
| Largest | Multi-step reasoning, hard code, ambiguous analysis | Opus |

Other families (GPT, Gemini) have similar tiers. Model names change often,
so check your provider's current lineup.

Rule: start small, test on about 10 real examples, upgrade only if quality fails.

## 2. What is a token?
A token is a small chunk of text, roughly 3/4 of a word. You pay per token,
for what you send and for what the model writes. Output tokens usually cost
more than input tokens. Check your provider's pricing page.

## 3. Send only what the AI needs
- **Extra pages:** if you need page 3 of a 10-page PDF, many tools still read
  every page you attach. Send only the page you need.
- **Formatting:** repeated headers and footers, extra blank lines and unneeded
  markup add tokens. Clean them, but keep structure that carries meaning,
  such as tables and headings.
- **Images:** crop, downscale, or extract the text first (OCR).
- **Chat history:** every reply re-sends the earlier messages. Summarize old turns.

## 4. Checklist
1. Pick the smallest model that does the job.
2. Send only the pages and text you need.
3. Clean formatting that carries no meaning.
4. Cut filler words and put fixed instructions first (prompt caching).
5. Limit the output (`max_tokens`, "answer in 3 bullets").
6. Crop images and summarize old chat turns.

## Tools to explore
- **tiktoken**: count tokens locally (OpenAI's tokenizer)
- **LLMLingua-2**: compresses long prompts
- **DSPy**: optimizes prompts against a metric you define

## Caveats
- `tiktoken` is OpenAI's tokenizer. Other models count tokens differently.
- The first run needs internet to download the tokenizer.
- Prices, image costs and PDF handling vary by provider. Measure your own case.

## License
MIT
