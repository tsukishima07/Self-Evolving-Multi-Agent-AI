import re, subprocess, sys, tempfile
from llm import ask
import os
def solve(task, lessons):
    system = "Write a Python solution. Reply with only one ```python code block."
    if lessons:
        system += "\nLessons from earlier mistakes:\n- " + "\n- ".join(lessons)
    reply = ask(system, task)
    m = re.search(r"```(?:python)?\n(.*?)```", reply, re.S)
    return m.group(1) if m else reply

def run_tests(code, tests):
    """NOT a secure sandbox: only a subprocess with a time limit."""
    with tempfile.TemporaryDirectory() as d:
        path = f"{d}/s.py"
        with open(path, "w", encoding="utf-8") as f:
            f.write(code + "\n\n" + tests)
        try:
            p = subprocess.run(
                [sys.executable, "-I", "-X", "utf8", path], cwd=d,
                env={"SYSTEMROOT": os.environ.get("SYSTEMROOT", "")},
                capture_output=True, encoding="utf-8", errors="replace",
                timeout=5)
        except subprocess.TimeoutExpired:
            return False, "Timed out"
        return p.returncode == 0, p.stderr[-800:]

def critique(task, code, error):
    return ask("You are a code critic. Explain the cause of the failure briefly.",
               f"Task: {task}\nCode:\n{code}\nError:\n{error}")

def reflect(task, review):
    return ask("Turn this mistake into ONE general coding lesson, under 25 words. "
               "Do not mention the specific task.", f"Task: {task}\nReview: {review}").strip()
