# Docker and Pipeline Lab

A tiny Flask task list to practise Docker, pipelines and test automation on.

## Run it (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```

Open http://localhost:5000.

## Endpoints

- `GET /`: the page
- `GET /health`: returns `{"status": "ok"}`
- `GET /api/tasks`: lists tasks
- `POST /api/tasks` with `{"title": "..."}`: returns 201, or 400 if the title is empty

## Practise

1. Write a `Dockerfile` and run the app in a container. Set `HOST=0.0.0.0`
   there, or the published port will not reach it.
2. Write tests for the API and the page.
3. Write a pipeline that runs the tests and builds the image.
