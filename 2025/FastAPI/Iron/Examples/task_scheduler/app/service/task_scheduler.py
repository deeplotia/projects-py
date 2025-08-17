from router.model.task import TaskPO
from model.task import Task
import heapq

class TaskSchedulerService:

    def __init__(self):
        self.tasks: list[Task] = []
        self.counter = 0

    def create_task(self, task_po: TaskPO):
        task = Task(**task_po.model_dump(exclude_none=True))

        self.counter += 1
        task.counter = self.counter
        heapq.heappush(self.tasks, task)
        return {"message": "Task successfully created"}

    def get_task(self) -> TaskPO:
        task = heapq.heappop(self.tasks)
        return TaskPO(**task.__dict__)

    def get_all_tasks(self):
        return self.tasks

    def delete_task(self, task_id: int):
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(i)
                heapq.heapify(self.tasks)
                return {"message": f"Task with id: {task_id} deleted"}
        return {"message": f"Task with id: {task_id} not found"}