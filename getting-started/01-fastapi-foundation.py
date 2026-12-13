from warnings import deprecated
from fastapi import FastAPI, Request
import uvicorn

app = FastAPI(
    title = "Swiggy Order Service",
    description = (
        "Meow Meow! "
        "Handles creation, tracking of delivery systems."
    ),
    version = "0.0.1",
    docs_url = "/docs",
    redoc_url = "/redoc",
    openapi_url = "/openapi.json"
)

@app.get("/")
def read_root():
    """Root Endpoint - Health Check"""

    # FastAPI automatically converts this dictionary to JSON
    return {"message" : "Welcome to swiggy order service", "status" : 200}

@app.get("/about")
def about():
    '''Returns API Metadata'''

    return {
        "service" : "order-service",
        "team" : "backend platform",
        "region" : "ap-south-1",
        "version" : "0.0.1"
    }

@app.get("/orders")
def list_orders():
    '''List Recent Orders'''
    return {
        "orders" : [
            {"id" : 1, "item" : "butter chicken", "status" : "delivered"},
            {"id" : 2, "item" : "masala dosa", "status" : "preparing"},
            {"id" : 3, "item" : "paneer tikka", "status" : "delivering"},
        ]
    }

@app.get("/orders/status")
def order_status():
    '''Get order status'''

    return {
        "total_today" : 2_000_000,
        "top_city" : "bengaluru"
    }

@app.get("/debug/request-info")
async def request_info(request: Request):
    '''Inspect the raw request object'''
    return {
        "method" : request.method,
        "url" : str(request.url),
        "headers": dict(request.headers),
        "path_params" : request.path_params,
        "query_params" : dict(request.query_params),
    }

@app.get(
    "/orders/active",
    description = ("Returns all orders that are currently being prepared."),
    tags=["orders"],
    response_description = "List of active order objects",
    deprecated = False
)
def get_active_order():
    '''This Docstring also appears in Docs'''
    return {
        "active_orders" : [
            {"id" : 1, "item" : "masala dosa", "status" : "out for delivery"}
        ]
    }

@app.get("/restaurants", tags = ["restaurants"])
def list_restro():
    '''Another docstring'''
    return {
        "restaurants" : [
            {"test" : "test"}
        ]
    }



