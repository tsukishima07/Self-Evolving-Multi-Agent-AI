from agents import solve, run_tests, critique, reflect
from problems import PRACTICE, UNSEEN

def silent(kind, data):
    pass

def score(problems, lessons, emit=silent):
    failures = []
    for task, tests in problems:
        code = solve(task, lessons)
        ok, error = run_tests(code, tests)
        emit("attempt", {"task": task, "code": code, "passed": ok, "error": error})
        if not ok:
            failures.append((task, code, error))
    return len(problems) - len(failures), failures

def evolve(rounds=3, emit=silent):
    lessons = []
    best, failures = score(PRACTICE, lessons, emit)
    for n in range(rounds):
        print(f"Round {n}: {best}/{len(PRACTICE)}, {len(lessons)} lessons")
        emit("round", {"round": n, "score": best, "total": len(PRACTICE), "lessons": lessons})
        if not failures:
            break
        for task, code, error in failures:
            review = critique(task, code, error)
            lesson = reflect(task, review)
            new_score, new_failures = score(PRACTICE, lessons + [lesson], emit)
            kept = new_score > best
            emit("lesson", {"review": review, "lesson": lesson, "score": new_score, "kept": kept})
            if kept:
                lessons.append(lesson)
                best, failures = new_score, new_failures
                print("  kept:", lesson)
                break
        else:
            print("  no useful lesson this round")
    emit("final_practice", {"score": best, "total": len(PRACTICE), "lessons": lessons})
    return lessons

def experiment(emit=silent):
    lessons = evolve(emit=emit)
    for label, used in (("no lessons", []), ("with lessons", lessons)):
        n = score(UNSEEN, used, emit)[0]
        print(f"Unseen, {label}: {n}/{len(UNSEEN)}")
        emit("unseen", {"setup": label, "score": n, "total": len(UNSEEN)})

if __name__ == "__main__":
    experiment()
