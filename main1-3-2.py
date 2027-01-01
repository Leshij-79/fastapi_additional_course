import re
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()


def get_accept_header(accept_header):
    match = re.search(r"application/vnd\.mycompany\.v(\d+)\+json", accept_header)

    if accept_header and match and match.group(1) in ("1", "2"):
        return int(match.group(1))

    return None


@app.get("/report")
async def get_report(request: Request):
    accept_header = request.headers.get("Accept")
    accept_header_in = get_accept_header(accept_header)

    if accept_header_in == 1:
        return JSONResponse(
            status_code=200,
            content={"version": accept_header_in, "total": 3},
            media_type="application/vnd.mycompany.v1+json",
            headers={"Vary": "Accept"},
        )
    elif accept_header_in == 2:
        return JSONResponse(
            status_code=200,
            content={"version": accept_header_in, "items": [1, 2, 3]},
            media_type="application/vnd.mycompany.v2+json",
            headers={"Vary": "Accept"},
        )
    else:
        return JSONResponse(
            status_code=406,
            content={"detail": "Not Acceptable"},
            headers={"Vary": "Accept"},
        )
