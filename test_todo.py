import pytest

from todo import TodoList


@pytest.fixture
def todo_list() -> TodoList:
    return TodoList()


def test_add_and_list_tasks(todo_list: TodoList) -> None:
    todo_list.add_task("整理需求文件")
    todo_list.add_task("補寫單元測試")

    tasks = todo_list.list_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "整理需求文件"
    assert tasks[0].completed is False
    assert tasks[1].title == "補寫單元測試"
    assert tasks[1].completed is False


def test_add_task_strips_whitespace(todo_list: TodoList) -> None:
    added = todo_list.add_task("  撰寫軟工報告  ")
    assert added.title == "撰寫軟工報告"
    assert todo_list.list_tasks()[0].title == "撰寫軟工報告"


@pytest.mark.parametrize("invalid_title", ["", "   ", "\t\n"])
def test_add_empty_or_whitespace_task_raises(
    todo_list: TodoList, invalid_title: str
) -> None:
    with pytest.raises(ValueError, match="不可為空白"):
        todo_list.add_task(invalid_title)


def test_add_duplicate_task_raises(todo_list: TodoList) -> None:
    todo_list.add_task("提交 GitHub Actions")

    with pytest.raises(ValueError, match="已存在"):
        todo_list.add_task("  提交 GitHub Actions  ")


def test_complete_task_and_filter_lists(todo_list: TodoList) -> None:
    todo_list.add_task("任務 A")
    todo_list.add_task("任務 B")

    done = todo_list.complete_task("任務 A")
    assert done.completed is True

    completed_tasks = todo_list.list_tasks(completed=True)
    pending_tasks = todo_list.list_tasks(completed=False)

    assert [t.title for t in completed_tasks] == ["任務 A"]
    assert [t.title for t in pending_tasks] == ["任務 B"]
    assert todo_list.count_pending() == 1


def test_complete_nonexistent_task_raises(todo_list: TodoList) -> None:
    with pytest.raises(KeyError, match="找不到待辦事項"):
        todo_list.complete_task("不存在的項目")


def test_complete_already_completed_task_raises(todo_list: TodoList) -> None:
    todo_list.add_task("完成部署")
    todo_list.complete_task("完成部署")

    with pytest.raises(ValueError, match="已完成"):
        todo_list.complete_task("完成部署")


def test_delete_task_success(todo_list: TodoList) -> None:
    todo_list.add_task("要刪除的項目")
    todo_list.add_task("保留的項目")

    removed = todo_list.delete_task("要刪除的項目")
    assert removed.title == "要刪除的項目"
    assert [t.title for t in todo_list.list_tasks()] == ["保留的項目"]


def test_delete_nonexistent_task_raises(todo_list: TodoList) -> None:
    with pytest.raises(KeyError, match="找不到待辦事項"):
        todo_list.delete_task("幽靈任務")


def test_list_tasks_returns_isolated_copy(todo_list: TodoList) -> None:
    todo_list.add_task("原始任務")

    snapshot = todo_list.list_tasks()
    snapshot[0].completed = True
    snapshot.clear()

    current = todo_list.list_tasks()
    assert len(current) == 1
    assert current[0].completed is False
