# Installation

pip install pandas

### ⏱️ Takes 15-30 seconds

uv pip install pandas

### ⚡ Takes 1-2 seconds

---

# Traditional way

### Create virtual environment

python -m venv .venv

- Activate it (different per OS!)

- Windows: .venv\Scripts\activate

- Mac/Linux: source .venv/bin/activate

- Install packages

```sh
pip install requests pandas numpy
```

### Save dependencies

- pip freeze > requirements.txt

---

# With UV

### Everything in one command

uv init
uv add requests pandas numpy

---

# Install on MAC

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

# Quick commands

### Create new project

- uv init my-project

### Add packages

- uv add requests pandas

### Install from existing project

- uv sync

### Run Python

- uv run python script.py
