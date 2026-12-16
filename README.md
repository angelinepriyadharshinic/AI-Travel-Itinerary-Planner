# AI Travel Itinerary Planner (AI-21)

**Course:** Generative AI Mini-Project  
**Stack:** Python, Streamlit, Groq API, Pandas

## Problem
Travellers need a day-wise city itinerary based on interests, entry-fee budget and trip duration.

## Dataset
`data/attractions.csv` contains 80 synthetic sample attraction records across eight Indian cities. It is for software demonstration, not authoritative travel information.

## Run locally
1. Install Python 3.10+.
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your Groq API key as `GROQ_API_KEY=...`.
4. Export the key in your terminal (`export GROQ_API_KEY=...` on macOS/Linux) or use Streamlit secrets.
5. Run `streamlit run app.py`.

## AI workflow
Pandas filters the CSV. Only filtered attraction rows and needed columns are sent to Groq. The model returns JSON. Python validates dataset-only attraction names, duplicates, opening days and the 8-hour daily limit. Python calculates all cost/hour totals.

## Model
`llama-3.3-70b-versatile` via Groq API. Model availability may change; verify in the Groq console.

## Prompt
See `prompts/itinerary_prompt.md`.

## Testing
See `test-log.md` and `4-ai-mini-project/test_validation.py`. Execute the tests and update actual results before submission.

## Responsible AI
The included dataset is synthetic. Real opening days, prices and visit times must be verified before travel. No personal or confidential data is needed.

## Deploy
Push this repository to GitHub, create a Streamlit Community Cloud app pointing to `app.py`, and add `GROQ_API_KEY` under App settings → Secrets. Never commit `.env` or API keys.

## Live app
Add your deployed Streamlit URL here after successful deployment.
