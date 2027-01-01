from fastapi import APIRouter, FastAPI, Header, HTTPException

app = FastAPI()

version_status = APIRouter(prefix="/v{version}/status")
api_status = APIRouter(prefix="/status")


def build_status(version: int):
    if version == 1:
        return {"version": 1, "status": "ok"}
    elif version == 2:
        return {"version": 2, "status": "ok"}
    else:
        raise HTTPException(status_code=400, detail="Unsupported API version")


@version_status.get("/")
async def get_version_status(version: int):
    return build_status(version)


@api_status.get("")
async def get_api_status(x_api_version: str = Header(default=None)):
    if x_api_version == "1" or x_api_version is None:
        return {'version': 1, 'status': 'ok'}
    elif x_api_version == "2":
        return {"version": 2, "status": "ok"}
    else:
        raise HTTPException(status_code=400, detail="Unsupported API version")


app.include_router(api_status, prefix="/api")
app.include_router(version_status, prefix="/api")
