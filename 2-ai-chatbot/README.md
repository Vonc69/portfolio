# AI Customer-Support Chatbot

A chatbot that answers customer questions from your own FAQ / knowledge base, using retrieval + an LLM (RAG).

## Features
- Retrieves the most relevant FAQ entries for every question (TF-IDF scoring, no extra dependencies)
- Sends them to an LLM as context, so answers stay accurate and on-brand
- Works with **Ollama** (local, free), **OpenAI** or any OpenAI-compatible API
- Remembers the conversation (last 3 turns)
- Offline mode: answers straight from the FAQ when no LLM is configured
- Unknown questions are handed off to a human instead of guessing

## Run
```bash
python bot.py                      # offline FAQ mode
LLM_URL=http://localhost:11434/v1/chat/completions LLM_MODEL=llama3 python bot.py   # Ollama
```
Edit `faq.json` to use your own business data. Ready to plug into Telegram, a website widget or WhatsApp.

## Tests
```bash
pytest -q
```
