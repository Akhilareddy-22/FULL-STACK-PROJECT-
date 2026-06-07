from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from database import save_estimate

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="Templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )
from fastapi.responses import RedirectResponse

@app.get("/estimate")
async def estimate_page():
    return RedirectResponse(url="/")

@app.post("/estimate", response_class=HTMLResponse)
async def estimate(
    request: Request,
    project_name: str = Form(...),
    area: float = Form(...)
):
    total_cost = area * 2200
    cement = area * 0.4
    steel = area * 4
    bricks = area * 8

    save_estimate(project_name, area, total_cost, cement, steel, bricks)

    return templates.TemplateResponse(
        "report.html",
        {
            "request": request,
            "project_name": project_name,
            "area": area,
            "total_cost": round(total_cost),
            "cement": round(cement),
            "steel": round(steel),
            "bricks": round(bricks)
        }
    )