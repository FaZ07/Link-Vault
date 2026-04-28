import json

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, HttpUrl

from models import Link, SessionLocal
from scraper import fetch_metadata
from search import embed, semantic_search

app = FastAPI(title="LinkVault", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.mount("/static", StaticFiles(directory="static"), name="static")


class AddLink(BaseModel):
    url: str
    tags: str = ""


def serialize(link: Link) -> dict:
    return {
        "id": link.id,
        "url": link.url,
        "title": link.title,
        "description": link.description,
        "favicon": link.favicon,
        "tags": [t.strip() for t in link.tags.split(",") if t.strip()],
        "created_at": link.created_at.isoformat(),
    }


@app.get("/")
def root():
    return FileResponse("static/index.html")


@app.get("/links")
def get_links(q: str = ""):
    with SessionLocal() as db:
        all_links = db.query(Link).order_by(Link.created_at.desc()).all()
        if not q.strip():
            return [serialize(l) for l in all_links]
        results = semantic_search(q.strip(), all_links)
        return [serialize(l) for l in results]


@app.post("/links", status_code=201)
def add_link(req: AddLink):
    with SessionLocal() as db:
        if db.query(Link).filter(Link.url == req.url).first():
            raise HTTPException(status_code=409, detail="URL already saved")

        meta = fetch_metadata(req.url)
        text = f"{meta['title']} {meta['description']} {req.tags}"
        link = Link(
            url=req.url,
            title=meta["title"],
            description=meta["description"],
            favicon=meta["favicon"],
            tags=req.tags.strip(),
            embedding=json.dumps(embed(text)),
        )
        db.add(link)
        db.commit()
        db.refresh(link)
        return serialize(link)


@app.delete("/links/{link_id}", status_code=204)
def delete_link(link_id: int):
    with SessionLocal() as db:
        link = db.query(Link).filter(Link.id == link_id).first()
        if not link:
            raise HTTPException(status_code=404, detail="Not found")
        db.delete(link)
        db.commit()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
