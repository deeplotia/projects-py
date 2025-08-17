from fastapi import APIRouter
from router.model.task import TaskPO
from service.task_scheduler import TaskSchedulerService
#from service.task_scheduler import TaskSchedulerService # Use this if you are using @staticmethod
task_scheduler_service = TaskSchedulerService()

router = APIRouter(
    prefix = "/task"
)

@router.post("/")
def add_task(task: TaskPO):
    return task_scheduler_service.create_task(task)

@router.get("/next")
def get_task():
    return task_scheduler_service.get_task()

@router.delete("/{task_id}")
def delete_task(task_id: int):
    return task_scheduler_service.delete_task(task_id)

@router.get("/show")
def show_tasks():
    return task_scheduler_service.get_all_tasks()