from pydantic import BaseModel

class TaskPO(BaseModel):
    id: int
    name: str
    priority: int