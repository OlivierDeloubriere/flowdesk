from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from flowdesk.database import get_session
from flowdesk.models import Status, Task

router = APIRouter(prefix="/tasks", tags=["tasks"])
templates = Jinja2Templates(directory="flowdesk/templates")


@router.get("/", response_class=HTMLResponse)
async def list_tasks(request: Request, project_id: int | None = None) -> HTMLResponse:
    with get_session() as session:
        from sqlmodel import select
        statement = select(Task)
        if project_id:
            statement = statement.where(Task.project_id == project_id)
        tasks = session.exec(statement).all()
    return templates.TemplateResponse(request, "tasks.html", {"tasks": tasks, "Status": Status})


@router.post("/", response_class=HTMLResponse)
async def create_task(request: Request) -> HTMLResponse:
    form = await request.form()
    task = Task(
        title=str(form["title"]),
        description=str(form.get("description", "")),
        owner=str(form.get("owner", "")),
        project_id=int(form["project_id"]) if form.get("project_id") else None,
    )
    with get_session() as session:
        session.add(task)
        session.commit()
        tasks = session.query(Task).all()
    return templates.TemplateResponse(
        request, "partials/task_list.html", {"tasks": tasks, "Status": Status}
    )


@router.patch("/{task_id}/status", response_class=HTMLResponse)
async def update_task_status(
    task_id: int, request: Request
) -> HTMLResponse:
    form = await request.form()
    with get_session() as session:
        task = session.get(Task, task_id)
        if task:
            task.status = Status(str(form["status"]))
            session.add(task)
            session.commit()
        tasks = session.query(Task).all()
    return templates.TemplateResponse(
        request, "partials/task_list.html", {"tasks": tasks, "Status": Status}
    )
