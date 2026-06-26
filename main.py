from fastapi import FastAPI

app = FastAPI()

items = [
    {"id": 1, "name": "Item One"},
    {"id": 2, "name": "Item Two"},
    {"id": 3, "name": "Item Three"},
]

#  use decorator here 
@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/items")
def  get_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"]== item_id:
            return item
    return {"error": "item not found"}

@app.post("/items")
def create_item(item: dict):
    items.append(item)
    return item

