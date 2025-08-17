import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "app"))

from fastapi import FastAPI
from app.router.task import router as task_router


app = FastAPI()

app.include_router(task_router)

@app.get("/")
def api_description():
    return "Welcome to the task-scheduler api"