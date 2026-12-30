# Python Env & GitHub Setup (Day 1 - Task 1)

A simple Python project set up with a virtual environment (`venv`), `requirements.txt`, and Git tracking.

## Files

```text
task-01-python-env-setup/
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

1. Open terminal/CMD inside this folder:
```cmd
cd E:\uday\ten-python-internship\day-01\task-01-python-env-setup
```

2. Create a virtual environment:
```cmd
python -m venv .venv
```

3. Activate the virtual environment (Windows CMD):
```cmd
.venv\Scripts\activate
```

4. Install dependencies from `requirements.txt`:
```cmd
pip install -r requirements.txt
```

5. Run the Python script:
```cmd
python main.py
```

## Sample Output

```text
=== Python Environment Setup ===
Hello from Python!
Python Version : 3.11.9
OS             : Windows 10
Current Folder : E:\uday\ten-python-internship\day-01\task-01-python-env-setup
Status         : Setup Completed
```

## GitHub Push Steps

```cmd
git remote add origin https://github.com/uday407/python-env-setup.git
git push -u origin main
```
