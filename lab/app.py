from __future__ import annotations

import os
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from lab import __version__

APP_NAME = os.getenv("APP_NAME", "lab")
BUILD_SHA = os.getenv("BUILD_SHA", "dev")
BUILD_TIME = os.getenv("BUILD_TIME", "unknown")

app = FastAPI(title="Lab", version=__version__)
app.mount("/static", StaticFiles(directory="lab/static"), name="static")
templates = Jinja2Templates(directory="lab/templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"app_name": APP_NAME, "version": __version__, "build_sha": BUILD_SHA},
    )


@app.get("/games/lighthouse")
def lighthouse_redirect():
    return RedirectResponse(url="/games/lighthouse/", status_code=307)


@app.get("/games/lighthouse/", response_class=HTMLResponse)
def lighthouse(request: Request):
    return templates.TemplateResponse(
        request,
        "lighthouse.html",
        {"app_name": APP_NAME},
    )


@app.get("/games/sailing")
def sailing_redirect():
    return RedirectResponse(url="/games/sailing/", status_code=307)


@app.get("/games/sailing/", response_class=HTMLResponse)
def sailing(request: Request):
    return templates.TemplateResponse(
        request,
        "sailing.html",
        {"app_name": APP_NAME},
    )


COASTWATCH = "/games/coastwatch/"
MISSION_QUERIES = {
    "1": "", "2": "fleet", "3": "france", "4": "harbor",
    "5": "lowlands", "6": "heartland",
}


@app.get("/games/coastwatch/{level}/")
@app.get("/games/coastwatch/{level}")
def coastwatch_level(level: str):
    if level not in MISSION_QUERIES:
        raise HTTPException(status_code=404, detail="Unknown Coastwatch mission")
    query = MISSION_QUERIES[level]
    return RedirectResponse(COASTWATCH + ("?" + query if query else ""))


@app.get("/games/coastwatch")
@app.get(COASTWATCH)
def coastwatch(request: Request, level: str | None = None):
    if level is not None:
        return coastwatch_level(level)
    # The game compares the entire query literally, including any trailing '='.
    for number, query in MISSION_QUERIES.items():
        if query and query in request.query_params:
            if request.url.path != COASTWATCH or request.url.query != query:
                return coastwatch_level(number)
            break
    if request.url.path != COASTWATCH:
        return coastwatch_level("1")
    return FileResponse("lab/static/games/coastwatch/index.html", media_type="text/html")


@app.get("/blog", response_class=HTMLResponse)
def blog(request: Request):
    return templates.TemplateResponse(request, "blog.html", {"app_name": APP_NAME})


@app.get("/healthz")
def healthz():
    return {"status": "ok", "app": APP_NAME}


@app.get("/version")
def version():
    return {
        "app": APP_NAME,
        "version": __version__,
        "build_sha": BUILD_SHA,
        "build_time": BUILD_TIME,
        "server_time": datetime.now(timezone.utc).isoformat(),
    }
