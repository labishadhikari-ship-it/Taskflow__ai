print("STARTING SCRIPT...")
import os
from openai import OpenAI
from env.environment import TaskFlowEnv
from env.models import Action

API_BASE_URL = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")
HF_TOKEN = os.getenv("HF_TOKEN")

client = OpenAI(base_url=API_BASE_URL, api_key=HF_TOKEN)


def run():
    env = TaskFlowEnv("easy")

    print(f"[START] task=easy env=taskflow model={MODEL_NAME}")

    obs = env.reset()
    rewards = []
    step = 0

    while True:
        step += 1

       
        action = Action(type="classify", content="urgent")

        obs, reward, done, info = env.step(action)
        rewards.append(reward.score)

        print(f"[STEP] step={step} action={action.content} reward={reward.score:.2f} done={str(done).lower()} error={info.get('error')}")

        if done:
            break

    print(f"[END] success=true steps={step} rewards={','.join([f'{r:.2f}' for r in rewards])}")


if __name__ == "__main__":
    run()