from fastapi import FastAPI, APIRouter, HTTPException


app = FastAPI(title="Nested Users API")

# фейковые данные
_users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]

root_router = APIRouter()
users_router = APIRouter(prefix="/users")

@app.get('/')
async def main():
    return {"message": "Hello World"}

@root_router.get("/")
async def root():
    return {"message": "Hello WoW"}

@users_router.get("/")
async def get_users():
    return _users

@users_router.get("/{user_id}")
async def get_user(user_id: int):
    user = next((user for user in _users if user["id"] == user_id), None)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return {'id': user["id"], "name": user["name"]}

root_router.include_router(users_router)
app.include_router(root_router, prefix="/api")
