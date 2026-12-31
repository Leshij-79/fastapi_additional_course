from typing import Annotated

from fastapi import APIRouter, status, Path, FastAPI, HTTPException

app = FastAPI()

root_router_v1 = APIRouter(prefix="/tasks")
root_router_v2 = APIRouter(prefix="/tasks")


@root_router_v1.get("/", tags=["v1 Tasks"])
async def get_tasks_v1():
    return "Tasks in v1: Task 1, Task 2"


@root_router_v1.get("/{task_id}", tags=["v1 Tasks"])
async def get_task_v1(task_id: Annotated[int, Path(ge=1)]):
    if task_id <= 0:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

    return f"Task {task_id} in v1"


@root_router_v2.get("/", tags=["v2 Tasks"])
async def get_tasks_v2():
    return "Tasks in v2: Task 1 (open), Task 2 (closed)"


@root_router_v2.get("/{task_id}", tags=["v2 Tasks"])
async def get_task_v2(task_id: int):
    if task_id <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid task ID")

    return f"Task {task_id} in v2 with status: open"


@root_router_v2.get("/count", tags=["v2 Tasks"])
async def get_task_count():
    return "Total tasks in v2: 2"


app.include_router(root_router_v1, prefix="/api/v1")
app.include_router(root_router_v2, prefix="/api/v2")
