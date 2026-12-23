# se-todo-pytest-ci

軟體工程自主學習專案：使用 `pytest` 與 GitHub Actions 建立 Python `TodoList` 模組的自動化測試與 CI 流程。

作者：B1343042 高承宇

## 專案結構

- `todo.py`：`TodoItem` 資料類別與 `TodoList` 核心邏輯（新增、列出與篩選、標記完成、刪除、統計未完成數及基本防呆檢查）
- `test_todo.py`：使用 `pytest` 撰寫的 10 組單元測試函式（含參數化後共 12 項測試案例）
- `requirements.txt`：測試環境相依套件清單
- `.github/workflows/python-test.yml`：GitHub Actions 工作流程，在 `main` 分支收到 `push` 或 `pull_request` 時自動執行 `pytest -v`

## 本機執行方式

```bash
pip install -r requirements.txt
python todo.py
pytest -v
```

## CI 驗證流程

專案透過以下三次提交驗證 GitHub Actions 的攔截與通知機制：

1. 初次推送正常版本，確認工作流程通過（綠勾）。
2. 故意註解掉 `add_task` 的重複檢查，確認 CI 攔截失敗（紅叉）並指出 `test_add_duplicate_task_raises` 未拋出 `ValueError`。
3. 恢復重複檢查並重新推送，確認工作流程恢復通過（綠勾）。
