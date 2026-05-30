from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.post("/items/")
def create_items(name:str, price:float):
    return{"name":name, "price":price}

@app.put("/items/{item_id}")
def update_item(item_id:int, name:str, price:float):
    return{"item_id":item_id, "name":name , "price":price}







