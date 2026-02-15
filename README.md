# Lead Response Assistant 🏠

A small pipeline that analyzes customer property-issue reports, extracts structured intent, generates targeted follow-up diagnostic questions, and produces a careful, safety-first assistant reply.

---

## Quick start 🚀

1. Create (and activate) a Python virtual environment:

   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate      # Windows PowerShell / CMD
   ```

2. Install dependencies (example):

   ```bash
   pip install streamlit python-dotenv langchain-core langchain-groq langchain-huggingface
   ```

   (Or add the package list to `requirements.txt` and run `pip install -r requirements.txt`.)

3. Add required credentials to a `.env` file in the project root (already present in this repo example):

   ```env
   HUGGINGFACEHUB_API_TOKEN="your-hf-token"
   GROQ_API_KEY="your-groq-key"
   ```

   > Keep API keys secret — do NOT commit them to public repositories.

4. Run the Streamlit UI:

   ```bash
   streamlit run streamlit_app.py
   ```

   Or run the simple CLI/example pipeline:

   ```bash
   python main.py
   ```

---

## What it does 🔧

- `intent_extractor.py` — extracts structured JSON-like fields from free-text customer queries.
- `diagnostic.py` — asks targeted follow-up questions that would change the recommendation.
- `final_response.py` — composes a safe, empathetic, non-speculative assistant reply.
- `model.py` — configures the LLM backend (uses `langchain_groq` / `langchain_huggingface`).
- `prompt.py` — contains the prompt templates driving each pipeline step.
- `streamlit_app.py` — simple web UI to test the pipeline interactively.
- `main.py` — example run of the full pipeline that prints the assistant reply.
- `output.json` — example structured extraction output.

---

## Pipeline overview 🧭

1. Extract structured analysis from the customer query.
2. Generate up to 5 follow-up diagnostic questions (only those that change the recommendation).
3. Produce a concise, safety-forward assistant message referencing the structured data and questions.

---

## Example output

See `output.json` for a sample structured analysis (intent, urgency, missing info, etc.).

---

## Troubleshooting & tips ⚠️

- If the app errors on model load, check that `GROQ_API_KEY` and `HUGGINGFACEHUB_API_TOKEN` are set and valid.
- Model calls may require provider access and can incur usage costs — verify your account/quotas.
- To add or pin dependency versions, create a `requirements.txt` and/or `pyproject.toml`.

---

## Contributing & license

Contributions welcome — open a PR or issue. Add a `LICENSE` if you need an explicit license for this repo.

---

Maintainer: repository owner

