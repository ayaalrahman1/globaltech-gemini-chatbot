# GlobalTech Retail: Multi-Lingual Chatbot Strategy & Gemini Prototype

Deliverables for the GlobalTech Retail pitch (NexusGen AI).

## Contents

| Path | Description |
|---|---|
| `docs/strategy_memo.md` | Strategy memo for GlobalTech leadership: generative vs discriminative models, negative prompting, and the BLEU / human-in-the-loop evaluation plan |
| `src/gemini_bot_prototype.py` | Python prototype that calls the Gemini API using a negative prompt |
| `src/bleu_evaluation.py` | Computes BLEU (with sacreBLEU) on the sample translations; baseline score 26.1 |
| `data/sample_translations.csv` | 20 English-to-French sample sentences (source, human reference, machine translation) used for the BLEU discussion |
| `.env.example` | Template for the API key (copy to `.env`) |

## Running the prototype

1. Install the dependencies (Python 3.9+):
   ```bash
   pip install -r requirements.txt
   ```
2. Create your key file and add your own Gemini API key (from Google AI Studio):
   ```bash
   cp .env.example .env
   ```
3. Run the script:
   ```bash
   python src/gemini_bot_prototype.py
   ```

The script sends a hostile sample customer message (including a request for legal advice) with the negative prompt, and prints the bot's reply. If the key is missing or the API is unreachable, it prints a clear error message instead of crashing.

**Notes**
- The key is read from the `GEMINI_API_KEY` environment variable and is never stored in code. Do not commit `.env`.
- The default model is `gemini-3.5-flash-lite`. Model names change over time: if you get a 404 "model not found" error, set `GEMINI_MODEL` in `.env` to a currently available Gemini model.
- `google-generativeai` is a deprecated package (it prints a `FutureWarning`) but is used here as specified by the assignment. A future version should migrate to `google-genai`.
## BLEU evaluation

```bash
python src/bleu_evaluation.py
```

Prints the overall BLEU score for the 20-sentence English-to-French sample and the five lowest-scoring sentences for human review.

## Author

Aya Elrahman
```

Prints the overall BLEU score for the 20-sentence English-to-French sample and the five lowest-scoring sentences for human review.
