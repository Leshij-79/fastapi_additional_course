from fastapi import FastAPI, APIRouter, HTTPException, Header, Depends

app = FastAPI()

root_router = APIRouter(prefix="/notes")

def get_api_version(api_version: str = Header(None, alias="X-API-Version")):
    if api_version == "v1":
        return "v1"
    elif api_version == "v2":
        return "v2"
    raise HTTPException(status_code=400, detail="Invalid or missing API version")


@root_router.get("/")
async def get_notes(version: str = Depends(get_api_version)):
    if version == "v1":
        return "Notes in v1: Note 1, Note 2"
    elif version == "v2":
        return "Notes in v2: Note 1 (draft), Note 2 (published)"


@root_router.get("/{note_id}")
async def get_note(note_id: int, version: str = Depends(get_api_version)):
    if version == "v1":
        if note_id <= 0:
            raise HTTPException(status_code=400, detail="Invalid note ID")

        return f"Note {note_id} in v1"
    elif version == "v2":
        if note_id <= 0:
            raise HTTPException(status_code=400, detail="Invalid note ID")

        return f"Note {note_id} in v2 with status: draft"


@root_router.get("/count")
async def get_count(version: str = Depends(get_api_version)):
    if version == "v1":
        raise HTTPException(status_code=400, detail="Invalid or missing API version")
    elif version == "v2":
        return "Total notes in v2: 2"

    return None


app.include_router(root_router, prefix="/api")
