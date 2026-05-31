from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select

from flowdesk.database import get_session
from flowdesk.models import Project, Status, Task

router = APIRouter(prefix="/projects", tags=["projects"])
templates = Jinja2Templates(directory="flowdesk/templates")

SessionDep = Annotated[Session, Depends(get_session)]

@router.get("/", response_class=HTMLResponse)
async def list_projects(request: Request, session: SessionDep) -> HTMLResponse:
    projects = session.exec(select(Project)).all()
    return templates.TemplateResponse(request, "projects.html", {"projects": projects})


@router.post("/", response_class=HTMLResponse)
async def create_project(request: Request, session: SessionDep) -> HTMLResponse:
    form = await request.form()
    project = Project(
        name=str(form["name"]),
        description=str(form.get("description", "")),
    )
    session.add(project)
    session.commit()
    session.refresh(project)
    projects = session.exec(select(Project)).all()
    return templates.TemplateResponse(
        request, "partials/project_list.html", {"projects": projects}
    )

@router.delete("/{project_id}", response_class=HTMLResponse)
async def delete_project(
    request: Request, session: SessionDep, project_id: int
) -> HTMLResponse:
    project = session.get(Project, project_id)
    if project:
        session.delete(project)
        session.commit()
    projects = session.exec(select(Project)).all()
    return templates.TemplateResponse(
        request, "partials/project_list.html", {"projects": projects}
    )

@router.get("/{project_id}", response_class=HTMLResponse)
async def get_project(
    request: Request, session: SessionDep, project_id: int
) -> HTMLResponse:
    project = session.get(Project, project_id)
    tasks = session.exec(select(Task).where(Task.project_id == project_id)).all()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return templates.TemplateResponse(
        request, "project_detail.html", {"project": project, "tasks": tasks}
    )

@router.get("/{project_id}/tasks", response_class=HTMLResponse)
async def project_tasks_fragment(
    project_id: int,
    request: Request,
    session: SessionDep,
    view: str = "table",
) -> HTMLResponse:
    tasks = session.exec(select(Task).where(Task.project_id == project_id)).all()
    template = (
        "partials/task_table.html" if view == "table" else "partials/task_kanban.html"
    )
    return templates.TemplateResponse(
        request, template, {"tasks": tasks, "Status": Status}
    )