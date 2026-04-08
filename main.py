import uvicorn
from fastapi import FastAPI
from typing import Optional

from pydantic import BaseModel
from starlette.requests import Request

app = FastAPI()
@app.get("/")
async def root():
    return {"message": "Hello World"}
@app.get("/add/{number1}/{number2}")
async def get_numbers(number1: int, number2: int):
    return {"result": number1 + number2}
@app.get("/hello")
async def hello():
    return {"message": "Hello sandhya"}
@app.get("/mult/{number1}/{number2}")
async def mult(number1: int, number2: int):
    return {"result": number1 * number2}

@app.get("/products")

@app.get("/products")
async def products(
    category: Optional[str] = None,
    max_price: Optional[int] = None,
    available: Optional[bool] = None
):
    return {
        "filters": {
            "category": category,
            "max_price": max_price,
            "available": available
        }
    }


@app.get("/users/{user_id}/orders")
async def get_orders(
    user_id: int,
    status: Optional[str] = None, # Query parameter
    limit: int = 5                # Query parameter
):
    return {
        "user_id": user_id,
        "status": status,
        "limit": limit
    }

@app.get("/movies/{genre}")
async def get_movies(
    genre: str,                 #Path parameter (required)
    year: Optional[int] = None, #Query parameter
    rating: Optional[float] = None
):
    return {
        "genre": genre,
        "year": year,
        "rating": rating
    }
@app.get("/customers/{customer_id}")
async def get_details(
        customer_id: int,
        status: Optional[str] = None,
        sort_by: Optional[str]= "date"
):
    return {
        "customer_id": customer_id,
        "status": status,
        "sort_by": sort_by
    }


# Request body model
class User(BaseModel):
    name: str
    age: int
    email: str
@app.post("/customers")
async def create_customer(user  : User):
    request_data = user.name

    return {"message": "Hello sandhya"}





if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
