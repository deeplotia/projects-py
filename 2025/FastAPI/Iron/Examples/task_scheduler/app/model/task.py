from pydantic import BaseModel, Field
# todo/done: To use objects with heapq you can use __lt__

class Task(BaseModel):
    id: int
    name: str
    priority: int
    counter: int = Field(default=0, exclude=True)
    #schedule: Schedule
    #requested_at: datetime = None

    def __lt__(self, other) -> bool:
        if self.priority != other.priority:
            return self.priority < other.priority # sort by priority ascending
            #return self.priority > other.priority  # sort by priority descending

        return self.counter < other.counter
