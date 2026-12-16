# TraceLens

TraceLens is an incident detection and investigation platform. The first milestone provides a minimal FastAPI service and a health endpoint.

## Local development

Create and activate a virtual environment, then install the app with its development tools:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

Start the development server:

```powershell
python -m uvicorn tracelens.main:app --reload
```

Open <http://127.0.0.1:8000/health> to check that the service is responding. FastAPI's interactive API documentation is available at <http://127.0.0.1:8000/docs>.

Run the health endpoint test:

```powershell
python -m pytest
```
