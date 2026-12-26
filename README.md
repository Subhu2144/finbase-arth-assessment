# FinBase AI — ARTH assessment prototype

Python FastAPI with a dependency-light HTML/JS interface. Six supplied PDFs are processed at startup. Section/FAQ-aware overlapping chunks retain page, source and category. TF-IDF plus 96-dimensional latent semantic analysis embeddings support hybrid cosine/lexical ranking. SQLite stores chunk metadata and dense vectors; exact NumPy search is suitable for this small dataset. The index is rebuilt on startup. This is not a dedicated vector database or pretrained neural embedding model.

## Run
Python 3.11 recommended. `pip install -r requirements.txt`, then `uvicorn app:app --port 8000`. Open http://localhost:8000. API docs at `/docs`, health at `/health`, POST `/api/chat` accepts `question` and optional `previous`.

Optional Gemini generation: set environment variable `GEMINI_API_KEY` and optionally `GEMINI_MODEL`. No key is required for extractive mode. Check provider quotas before enabling. The hosted LLM path has not been tested with a real key. Extractive fallback quotes the highest-ranked evidence, which can be incomplete or irrelevant; relevance is not a probability. LLM citations are retrieved candidates, not verified claim-level citations. No user data should be entered.

```mermaid
flowchart LR
 PDF[Six PDFs] --> C[Clean and chunk] --> E[TF-IDF and LSA] --> V[SQLite vectors]
 Q[Question] --> R[Hybrid retrieval]
 V --> R --> G[Optional Gemini or extractive fallback] --> A[Answer and PDF references]
```

## Evaluation
Run `python evaluate.py`. `evaluation.json` contains actual offline results, including document-level source checks and simple expected substring checks. These are proxies, not human-verified answer correctness or full chunk-level precision/recall. Targeted tests were tuned and rerun. Follow-up handling is heuristic. Tables are extracted as text; verify column alignment manually. Unsupported-query safeguards are limited and not production-grade. The deployed browser UI was tested with UPI PIN reset, Neo cashback and an unsupported weather question.

## Deployment
A Render blueprint is included; check free plan availability and upload rights for supplied PDFs before making a repository or app public. Create a GitHub repository, push this directory, and connect it to a Python web service using the blueprint or equivalent settings. Set the Gemini key privately if available. Test the public URL and `/docs`. Do not commit secrets. Live application: https://finbase-arth-assessment.onrender.com/

API docs: https://finbase-arth-assessment.onrender.com/docs

Explanation video (under 5 minutes, synthesized narration, actual browser screenshots): https://finbase-arth-assessment.onrender.com/sources/FinBase_ARTH_Explanation.mp4

The repository is public with the candidate’s authorization for assessment review. Video hosting is through the same free web service, so cold starts are possible.

### Verified local checks
Run `pip install -r requirements-dev.txt` then `python -m unittest -v test_app`.
The six API smoke tests passed, as recorded in test_results.txt. The nine targeted evaluation cases achieved 9/9 source-or-abstention checks and 6/6 expected answer substring checks after tuning. These are in-sample checks, not an independent benchmark. The exact supplied six PDFs were compared byte-for-byte with the original assignment archive. No LLM API key was used for these offline checks. Public browser tests were subsequently verified in extractive mode.
