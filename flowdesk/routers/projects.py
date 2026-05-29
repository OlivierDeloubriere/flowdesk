from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from flowdesk.database import get_session
from flowdesk.models import Project

router = APIRouter(prefix="/projects", tags=["projects"])
templates = Jinja2Templates(directory="flowdesk/templates")


@router.get("/", response_class=HTMLResponse)
async def list_projects(request: Request) -> HTMLResponse:
    with get_session() as session:
        projects = session.query(Project).all()
    return templates.TemplateResponse(
        "projects.html", {"request": request, "projects": projects}
    )


@router.post("/", response_class=HTMLResponse)
async def create_project(request: Request) -> HTMLResponse:
    form = await request.form()
    project = Project(
        name=str(form["name"]),
        description=str(form.get("description", "")),
    )
    with get_session() as session:
        session.add(project)
        session.commit()
        session.refresh(project)
        projects = session.query(Project).all()
    return templates.TemplateResponse(
        "partials/project_list.html", {"request": request, "projects": projects}
    )
