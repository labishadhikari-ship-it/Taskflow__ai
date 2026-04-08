from typing import Tuple, Dict, Any
from .models import Observation, Action, Reward
from .tasks import TASK_GENERATORS
from .grader import get_grader


class TaskFlowEnv:

    def __init__(self, level="easy"):
        self.level = level
        self.max_steps = 10
        self.reset()

    def reset(self):
        self.task = TASK_GENERATORS[self.level]()
        self.actions = []
        self.step_count = 0
        self.done = False
        return self._obs()

    def step(self, action: Action) -> Tuple[Observation, Reward, bool, Dict]:
        self.step_count += 1
        act = action.model_dump()
        self.actions.append(act)

        grader = get_grader(self.level)

        if self.level == "easy":
            score = grader(self.actions, self.task["expected"])
        else:
            score = grader(self.actions, self.task["expected_order"])

        done = self.step_count >= self.max_steps or score >= 1.0
        self.done = done

        return self._obs(), Reward(score=score), done, {"error": None}

    def state(self):
        return {"actions": self.actions}

    def _obs(self):
        return Observation(
            current_task=self.task["description"],
            task_level=self.level,
            inbox=self.task.get("inbox", []),
            tasks=self.task.get("tasks", []),
            step_count=self.step_count,
            max_steps=self.max_steps
        )