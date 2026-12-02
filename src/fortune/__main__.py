from . import fortune as _fortune
from . import get_files
from fastapi import FastAPI
from os.path import basename

app = FastAPI()
resp = {}


@app.get("/")
@app.get("/sources/{source_id}")
def fortune(source_id: str | None = None):
    resp.clear()
    resp["fortune"] = _fortune(filter=source_id)
    return resp


@app.get("/sources")
def get_source_files():
    resp.clear()
    fullpathfls = get_files()
    sources = []
    for f in fullpathfls:
        sources.append(basename(f))
    resp["sources"] = sources
    return resp
