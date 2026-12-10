# Backend

From the repository root, start the API with:

```powershell
uv run --directory backend uvicorn app.main:app --reload
```

The backend directory is the Python working directory because the `app` package
is located at `backend/app`. Set `DATABASE_URL` in `backend/.env` before
starting the API.