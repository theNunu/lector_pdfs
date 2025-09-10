from typing import Union

from fastapi import FastAPI

app = FastAPI(title="un lector de pdfs",
              description = "leer pdfs con ollama")


@app.get("/")
def read_root():
    return {"message": "el enrutamiento funciona"}


# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: Union[str, None] = None):
#     return {"item_id": item_id, "q": q}