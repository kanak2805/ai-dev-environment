from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.routes import router
from app.services.database import init_db

app = FastAPI(
    title="Enterprise AI Assistant",
    version="1.0.0"
)

init_db()

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(
    directory="templates"
)

app.include_router(router)

@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request
        }
    )

@app.get("/health")
async def health():

    return {
        "status": "healthy"
    }