from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()

# ---- Data model ----

class Bookmark(BaseModel):
    url: str
    title: str | None = None
    notes: str | None = None
    tags: str | None = None

# ---- In-memory storage (for now) ----

bookmarks: dict[int, dict] = {} 
current_id: int = 1


@app.get("/")
def home():
    return {"status": "running"}



# ---- List all bookmarks ----

@app.get("/bookmarks")
def list_bookmarks(q: str |None=None):
    # return as a list instead of dict
    results=[]
    j=0
    for bookmark in bookmarks:
        if bookmarks[bookmark]==q:
            results[j]=bookmarks[bookmark]
            j+=1
    return list(bookmarks.values())


@app.post("/bookmarks")
def create_bookmark(b: Bookmark):
    global current_id

    bookmark_data = {
        "id": current_id,
        "url": b.url,
        "title": b.title,
    }

    bookmarks[current_id] = bookmark_data
    current_id += 1

    return bookmark_data


@app.get("/bookmarks")
def list_bookmarks(q: str |None=None):
    return list(bookmarks.values())


@app.get("/bookmarks/{bookmark_id}")
def get_bookmark(bookmark_id: int):
    if bookmark_id not in bookmarks:
        raise HTTPException(status_code=404, detail="Bookmark not found")
    return bookmarks[bookmark_id]


@app.delete("/bookmarks/{bookmark_id}")
def delete_bookmark(bookmark_id: int):
    if bookmark_id not in bookmarks:
        raise HTTPException(status_code=404, detail="Bookmark not found")

    deleted = bookmarks.pop(bookmark_id)
    return {"deleted": deleted}

@app.put("/bookmarks/{bookmark_id}")
def update_bookmark(bookmark_id: int, b: Bookmark):
    if bookmark_id not in bookmarks:
        raise HTTPException(status_code=404, detail="Bookmark not found" )
    
    update={
        "id": bookmark_id,
        "url": b.url,
        "title": b.title,
        "notes": b.notes,
        "tags": b.tags,
    }
    return {"Changes were made to ":bookmark_id}