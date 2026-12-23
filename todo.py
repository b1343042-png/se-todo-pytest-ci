from dataclasses import dataclass, replace


@dataclass
class TodoItem:
    title: str
    completed: bool = False


class TodoList:
    """精簡的待辦清單核心邏輯，負責新增、查詢、完成、刪除與基本防呆檢查。"""

    def __init__(self) -> None:
        self._tasks: list[TodoItem] = []

    def _normalize_title(self, title: str) -> str:
        if not isinstance(title, str):
            raise ValueError("待辦事項名稱必須為字串")
        clean_title = title.strip()
        if not clean_title:
            raise ValueError("待辦事項名稱不可為空白")
        return clean_title

    def _find_index(self, title: str) -> int:
        clean_title = self._normalize_title(title)
        for idx, item in enumerate(self._tasks):
            if item.title == clean_title:
                return idx
        raise KeyError(f"找不到待辦事項：{clean_title}")

    def add_task(self, title: str) -> TodoItem:
        clean_title = self._normalize_title(title)
        if any(item.title == clean_title for item in self._tasks):
        
            raise ValueError(f"待辦事項已存在：{clean_title}")
        new_item = TodoItem(title=clean_title)
        self._tasks.append(new_item)
        return replace(new_item)

    def list_tasks(self, completed: bool | None = None) -> list[TodoItem]:
        if completed is None:
            return [replace(item) for item in self._tasks]
        return [replace(item) for item in self._tasks if item.completed is completed]

    def complete_task(self, title: str) -> TodoItem:
        idx = self._find_index(title)
        target = self._tasks[idx]
        if target.completed:
            raise ValueError(f"待辦事項已完成：{target.title}")
        target.completed = True
        return replace(target)

    def delete_task(self, title: str) -> TodoItem:
        idx = self._find_index(title)
        return self._tasks.pop(idx)

    def count_pending(self) -> int:
        return sum(1 for item in self._tasks if not item.completed)


if __name__ == "__main__":
    todo = TodoList()
    todo.add_task("撰寫 pytest 單元測試")
    todo.add_task("設定 GitHub Actions")
    todo.complete_task("撰寫 pytest 單元測試")

    print("目前待辦清單：")
    for task in todo.list_tasks():
        status = "已完成" if task.completed else "未完成"
        print(f"- [{status}] {task.title}")
    print(f"尚未完成項目數：{todo.count_pending()}")

    todo.delete_task("設定 GitHub Actions")
    print(f"刪除後剩餘項目數：{len(todo.list_tasks())}")
