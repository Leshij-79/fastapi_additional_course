from fastapi import FastAPI, APIRouter

app = FastAPI()

root_router = APIRouter(prefix="/company")
departments_router = APIRouter(prefix="/departments/{dept_id}")
teams_router = APIRouter(prefix="/teams/{team_id}")
employees_router = APIRouter(prefix="/employees/{emp_id}")


@root_router.get("", tags=["company"])
async def get_company():
    return "This is the company level"


@departments_router.get("", tags=["departments"])
async def get_department(dept_id: int):
    return f"This is department {dept_id}"


@teams_router.get("", tags=["teams"])
async def get_team(dept_id: int, team_id: int):
    return f"This is team {team_id} in department {dept_id}"


@employees_router.get("", tags=["employees"])
async def get_employee(dept_id: int, team_id: int, emp_id: int):
    return f"This is employee {emp_id} in team {team_id}, department {dept_id}"


teams_router.include_router(employees_router)
departments_router.include_router(teams_router)
root_router.include_router(departments_router)
app.include_router(root_router, prefix="/api")
