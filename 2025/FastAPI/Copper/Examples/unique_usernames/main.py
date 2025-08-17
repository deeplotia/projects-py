from fastapi import FastAPI
from src.router.usernames import router as usernames_router

app = FastAPI()

app.include_router(usernames_router)

@app.get("/")
def main():
    return "Welcome!"

