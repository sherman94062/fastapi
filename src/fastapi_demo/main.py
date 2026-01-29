"""Main FastAPI application."""

from fastapi import Depends, FastAPI

from fastapi_demo.auth import validate_token

app = FastAPI(
    title="FastAPI Demo",
    description="A simple FastAPI demo application",
    version="0.1.0",
)


@app.get("/")
def read_root():
    """Root endpoint returning a welcome message (public)."""
    return {"message": "Hello, World!"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    """Get an item by ID with optional query parameter (public)."""
    return {"item_id": item_id, "q": q}


@app.post("/items/")
def create_item(name: str, price: float):
    """Create a new item (public)."""
    return {"name": name, "price": price}


# Protected endpoints - require valid Auth0 token


@app.get("/protected")
async def protected_endpoint(token_payload: dict = Depends(validate_token)):
    """A protected endpoint that requires authentication."""
    return {
        "message": "You have access to this protected resource",
        "token_claims": token_payload,
    }


@app.get("/me")
async def get_current_user(token_payload: dict = Depends(validate_token)):
    """Get information about the authenticated user."""
    return {
        "sub": token_payload.get("sub"),
        "scope": token_payload.get("scope"),
        "permissions": token_payload.get("permissions", []),
    }
