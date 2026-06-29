# Search Notes Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add case-insensitive keyword search across note titles and contents.

**Architecture:** Keep the current single-file CLI structure. Add one `search_notes()` function that loads notes, accepts a keyword, filters with `in` and `lower()`, and prints matches; then connect it to the existing menu.

**Tech Stack:** Python standard library (`json`, `unittest`, `unittest.mock`, `contextlib`, `io`)

---

### Task 1: Search function

**Files:**
- Modify: `main.py`
- Create: `tests/test_main.py`

- [ ] **Step 1: Write failing search tests**

```python
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class SearchNotesTest(unittest.TestCase):
    def run_search(self, keyword, notes):
        output = io.StringIO()
        with patch("builtins.input", return_value=keyword):
            with patch("main.load_notes", return_value=notes):
                with redirect_stdout(output):
                    main.search_notes()
        return output.getvalue()

    def test_searches_title_and_ignores_case(self):
        result = self.run_search(
            "python",
            [{"title": "Python 学习", "content": "函数"}],
        )
        self.assertIn("Python 学习", result)

    def test_searches_content(self):
        result = self.run_search(
            "Agent",
            [{"title": "AI", "content": "学习 Agent 开发"}],
        )
        self.assertIn("学习 Agent 开发", result)

    def test_reports_no_matches(self):
        result = self.run_search(
            "Java",
            [{"title": "Python", "content": "函数"}],
        )
        self.assertIn("未找到相关笔记", result)

    def test_reports_empty_notes(self):
        result = self.run_search("Python", [])
        self.assertIn("暂无笔记", result)


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 2: Run tests and confirm they fail**

Run: `python -m unittest discover -s tests -v`

Expected: four errors containing `AttributeError: module 'main' has no attribute 'search_notes'`.

- [ ] **Step 3: Add the minimal search implementation above `main()`**

```python
def search_notes():
    notes = load_notes()

    if len(notes) == 0:
        print("暂无笔记")
        return

    keyword = input("请输入搜索关键词: ").lower()
    found = False

    for i in range(len(notes)):
        note = notes[i]
        title = note["title"].lower()
        content = note["content"].lower()

        if keyword in title or keyword in content:
            print(i + 1, note["title"], "-", note["content"])
            found = True

    if found == False:
        print("未找到相关笔记")
```

- [ ] **Step 4: Run tests and confirm they pass**

Run: `python -m unittest discover -s tests -v`

Expected: `Ran 4 tests` followed by `OK`.

- [ ] **Step 5: Commit the search function**

```bash
git add main.py tests/test_main.py
git commit -m "feat: add note search"
```

### Task 2: Menu integration

**Files:**
- Modify: `main.py`
- Modify: `tests/test_main.py`

- [ ] **Step 1: Add a failing menu integration test inside `SearchNotesTest`**

```python
    def test_menu_opens_search_and_then_exits(self):
        output = io.StringIO()
        notes = [{"title": "Python", "content": "学习函数"}]

        with patch("builtins.input", side_effect=["4", "python", "5"]):
            with patch("main.load_notes", return_value=notes):
                with redirect_stdout(output):
                    main.main()

        result = output.getvalue()
        self.assertIn("Python", result)
        self.assertIn("已退出", result)
```

- [ ] **Step 2: Run tests and confirm the new test fails**

Run: `python -m unittest discover -s tests -v`

Expected: the menu test fails because option `4` currently exits before searching.

- [ ] **Step 3: Add search to the menu and move exit to option 5**

```python
def main():
    while True:
        print("\n笔记工具")
        print("1. 添加笔记")
        print("2. 查看笔记")
        print("3. 删除笔记")
        print("4. 搜索笔记")
        print("5. 退出")

        choice = input("请选择: ")

        if choice == "1":
            add_note()
        elif choice == "2":
            list_notes()
        elif choice == "3":
            delete_note()
        elif choice == "4":
            search_notes()
        elif choice == "5":
            print("已退出")
            break
        else:
            print("无效选择")
```

- [ ] **Step 4: Run the full test suite**

Run: `python -m unittest discover -s tests -v`

Expected: `Ran 5 tests` followed by `OK`.

- [ ] **Step 5: Manually verify the CLI**

Run: `python main.py`

Add one note containing `Python`, select option `4`, search for `python`, verify the note is displayed, and select option `5` to exit.

- [ ] **Step 6: Commit menu integration**

```bash
git add main.py tests/test_main.py
git commit -m "feat: connect search to notes menu"
```
