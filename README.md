# TaskFlow AI – Smart Work Assistant Environment

## Overview

This project simulates a real-world AI assistant performing tasks such as:

* Email classification
* Task scheduling
* Workflow optimization

The agent interacts with the environment step-by-step and receives rewards based on performance.

---

## How it works

* The environment provides a task
* The agent takes an action
* The grader evaluates the action
* A reward (0.0 to 1.0) is returned

---

## Project Structure

```
taskflow-ai/
│
├── inference.py
├── openenv.yaml
├── Dockerfile
├── README.md
├── requirements.txt
│
└── env/
    ├── __init__.py
    ├── environment.py
    ├── tasks.py
    ├── grader.py
    ├── models.py
```

---

## Setup Instructions

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Set environment variable (Windows CMD)

```
set HF_TOKEN=123
```

### 3. Run the project

```
python inference.py
```


## Output Format

The script prints the following lines:

* [START] at the beginning
* [STEP] for each action taken
* [END] after completion

Example:

```
[START] task=easy env=taskflow model=gpt-4.1-mini
[STEP] step=1 action=urgent reward=0.50 done=false error=null
[END] success=true steps=10 rewards=0.50,0.50,0.50
```


## Notes

* No heavy machine learning model is required
* Runs within limited CPU and memory
* Uses deterministic grading


## Objective

To simulate a real-world task environment for evaluating AI agents using reinforcement learning concepts.

