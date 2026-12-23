# Zippto Night Owl — Streamlit deployment

## Files
- `app.py` — Streamlit dashboard
- `requirements.txt` — Python dependencies
- `data/orders.csv`, `data/cost_rider_by_hour.csv`, `data/cost_sheet.json` — source data used by the app

## Deploy on Streamlit Community Cloud
1. Add `app.py`, `requirements.txt`, and the `data/` folder to the existing public GitHub repository.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Select **Create app** → **Deploy a public app** (wording may vary).
4. Choose the repository, branch, and `app.py` as the main file path.
5. Deploy. Wait for the app URL, then open it in an incognito/private window to verify that it loads without login.

Do not put credentials, tokens, or private data in the repository. This challenge dataset is included in the repository because the app needs it at runtime; verify that the challenge rules permit public redistribution of the supplied dataset before pushing it.
