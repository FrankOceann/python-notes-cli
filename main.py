import json


def load_notes():
    try:
        with open("notes.json", "r", encoding="utf-8") as file:
            notes = json.load(file)
            return notes
    except FileNotFoundError:
        return []


def save_notes(notes):
    with open("notes.json", "w", encoding="utf-8") as file:
        json.dump(notes, file, ensure_ascii=False, indent=2)


def add_note():
    title = input("请输入标题: ")
    content = input("请输入内容: ")

    note = {
        "title": title,
        "content": content
    }

    notes = load_notes()
    notes.append(note)
    save_notes(notes)

    print("笔记已保存")


def list_notes():
    notes = load_notes()

    if len(notes) == 0:
        print("暂无笔记")
        return

    for i in range(len(notes)):
        note = notes[i]
        print(i + 1, note["title"], "-", note["content"])

def delete_note():
    notes = load_notes()

    if len(notes) == 0:
        print("暂无笔记可删除")
        return

    list_notes()

    index_text = input("请输入要删除的笔记编号: ")

    try:
        index = int(index_text) - 1

        if index < 0 or index >= len(notes):
            print("编号不存在")
            return

        deleted_note = notes.pop(index)
        save_notes(notes)

        print("已删除:", deleted_note["title"])

    except ValueError:
        print("请输入数字编号")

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

def edit_note():
    notes = load_notes()

    if len(notes) == 0:
        print("暂无笔记可修改")
        return

    list_notes()

    index_text = input("请输入要修改的笔记编号: ")

    try:
        index = int(index_text) - 1

        if index < 0 or index >= len(notes):
            print("编号不存在")
            return

        new_title = input("请输入新标题: ")
        new_content = input("请输入新内容: ")

        notes[index]["title"] = new_title
        notes[index]["content"] = new_content

        save_notes(notes)

        print("笔记已修改")

    except ValueError:
        print("请输入数字编号")

def main():
    while True:
        print("\n笔记工具")
        print("1. 添加笔记")
        print("2. 查看笔记")
        print("3. 删除笔记")
        print("4. 搜索笔记")
        print("5. 修改笔记")
        print("6. 退出")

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
            edit_note()
        elif choice == "6":
            print("已退出")
            break
        else:
            print("无效选择")

if __name__ == "__main__":
    main()