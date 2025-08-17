from pydantic import BaseModel
from typing import Optional

class Schedule(BaseModel):
    id: int
    start: Optional[int] = None
    end: Optional[int] = None
    priority: int