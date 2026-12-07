"""Customer-support chatbot with FAQ retrieval (RAG-style) + any LLM.

- Finds the most relevant FAQ entries for each question (TF-IDF-like scoring).
- Sends them as context to an LLM: Ollama, OpenAI or any OpenAI-compatible API.
- Without an LLM configured, runs in offline mode and answers from the FAQ directly.
"""
import json
import math
import os
import re
import urllib.request
from collections import Counter
from pathlib import Path

LLM_URL = os.getenv("LLM_URL", "")          # e.g. http://localhost:11434/v1/chat/completions (Ollama)
LLM_MODEL = os.getenv("LLM_MODEL", "llama3")
LLM_KEY = os.getenv("LLM_API_KEY", "")

STOP = {"the", "a", "an", "is", "are", "do", "you", "your", "i", "can", "what", "how", "to", "of", "my", "me", "we"}


def tokens(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


class FAQIndex:
    def __init__(self, items):
        self.items = items
        self.docs = [Counter(tokens(i["q"] + " " + i["a"])) for i in items]
        df = Counter(w for d in self.docs for w in d)
        self.idf = {w: math.log((1 + len(items)) / (1 + n)) + 1 for w, n in df.items()}

    def search(self, query, k=2):
        q = tokens(query)
        scored = []
        for item, doc in zip(self.items, self.docs):
            score = sum(doc[w] * self.idf.get(w, 0) for w in q)
            if score > 0:
                scored.append((score, item))
        return [i for _, i in sorted(scored, key=lambda s: -s[0])[:k]]


def ask_llm(question, context, history):
    system = ("You are a friendly customer-support assistant. Answer ONLY using the facts below. "
              "If the answer is not there, say you will forward the question to a human.\n\n" + context)
    body = {"model": LLM_MODEL, "messages": [{"role": "system", "content": system}, *history,
                                              {"role": "user", "content": question}]}
    req = urllib.request.Request(LLM_URL, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json",
                                          **({"Authorization": f"Bearer {LLM_KEY}"} if LLM_KEY else {})})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["choices"][0]["message"]["content"].strip()


class Bot:
    def __init__(self, faq_path=Path(__file__).with_name("faq.json")):
        self.index = FAQIndex(json.loads(Path(faq_path).read_text()))
        self.history = []

    def reply(self, question):
        hits = self.index.search(question)
        if LLM_URL:
            context = "\n".join(f"Q: {h['q']}\nA: {h['a']}" for h in hits) or "(no matching facts)"
            answer = ask_llm(question, context, self.history[-6:])
        else:
            answer = hits[0]["a"] if hits else "I'm not sure about that. I'll forward your question to our team."
        self.history += [{"role": "user", "content": question}, {"role": "assistant", "content": answer}]
        return answer


if __name__ == "__main__":
    bot = Bot()
    print("Support bot (mode: %s). Type 'quit' to exit." % ("LLM" if LLM_URL else "offline FAQ"))
    while (q := input("You: ").strip()).lower() not in {"quit", "exit"}:
        print("Bot:", bot.reply(q))
