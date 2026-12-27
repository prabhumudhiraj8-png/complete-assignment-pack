# Assignment — Deploy FastAPI on Render

## Files
- `main.py`: API and endpoints.
- `requirements.txt`: Python dependencies.
- `render.yaml`: optional Render blueprint configuration.
- `.gitignore`: excludes local environment and cache files.

## Test locally (Windows)
```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Open `http://127.0.0.1:8000/`, `http://127.0.0.1:8000/students`, and `http://127.0.0.1:8000/docs`.

## Deploy
1. Create a GitHub repository named `fastapi-render-backend`; push these files to its root.
2. Sign in to Render → New → Web Service → connect the repository.
3. Root Directory: leave blank (repository root).
4. Runtime: Python.
5. Build Command: `pip install -r requirements.txt`
6. Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
7. Deploy. Copy the actual service URL from Render.
8. Test `<your-render-url>/`, `<your-render-url>/students`, and `<your-render-url>/docs`.

Render assigns the port through `$PORT`; binding to `0.0.0.0` makes the service reachable externally.
