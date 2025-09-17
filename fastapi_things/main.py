# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import APIRouter

app = FastAPI(
    title="Example API",
    # docs_url=None,
    # redoc_url=None,
    # openapi_url=None,
)


class Item(BaseModel):
    name: str
    price: float
    tags: list[str] = []


@app.get("/ping")
def ping():
    return {"ok": True}


@app.post("/items", response_model=Item)
def create_item(item: Item):
    # item is validated and parsed already
    return item



if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
