"""아주 단순한 할 일 목록 CLI — Wave 10 워크트리 실습용 데모 프로젝트."""
import json
import os

DB = os.path.join(os.path.dirname(__file__), "todos.json")


def load():
    if not os.path.exists(DB):
        return []
    with open(DB) as f:
        return json.load(f)


def save(todos):
    with open(DB, "w") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def add(text):
    todos = load()
    todos.append({"text": text, "done": False})
    save(todos)
    print(f"추가됨: {text}")


def list_all():
    for i, t in enumerate(load()):
        mark = "x" if t["done"] else " "
        print(f"[{mark}] {i}: {t['text']}")


def summary_stats():
    todos = load()
    total = len(todos)
    done = sum(1 for t in todos if t["done"])
    remaining = total - done
    return f"전체 {total}개 중 완료 {done}개, 남은 작업 {remaining}개"
