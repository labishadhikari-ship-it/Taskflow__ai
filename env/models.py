from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from enum import Enum


class TaskLevel(str, Enum):
    easy = "easy"
    medium = "medium"
    hard = "hard"


class Action(BaseModel):
    type: str
    content: str
    task_id: Optional[str] = None


class Observation(BaseModel):
    current_task: str
    task_level: TaskLevel
    inbox: List[Dict[str, Any]] = []
    calendar: List[Dict[str, Any]] = []
    tasks: List[Dict[str, Any]] = []
    history: List[str] = []
    step_count: int = 0
    max_steps: int = 20


class Reward(BaseModel):
    score: float