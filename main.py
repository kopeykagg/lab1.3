from student import Student
from binary_tree import BinaryTree

def is_target(s):
    return s.course == 3 and s.born_in_summer()

def demo_level1(tree):
    print("Рівень 1 — обхід in-order:")
    tree.print_table_inorder()
    print()

def demo_level2(tree):
    print("Рівень 2 — пошук: студенти 3-го курсу, народжені влітку")
    found = tree.find_by_condition(is_target)
    if not found:
        print("Нічого не знайдено")
    else:
        headers = ["ID", "Прізвище", "Ім'я", "Курс", "Дата народження"]
        widths = [10, 16, 16, 7, 16]
        print(" | ".join(h.ljust(w) for h, w in zip(headers, widths)))
        print("-+-".join("-" * w for w in widths))
        for s in found:
            row = s.as_row()
            row_fmt = [
                str(row[0]).ljust(widths[0]),
                str(row[1]).ljust(widths[1]),
                str(row[2]).ljust(widths[2]),
                str(row[3]).ljust(widths[3]),
                str(row[4]).ljust(widths[4]),
            ]
            print(" | ".join(row_fmt))
    print()

def demo_level3(tree):
    print("Рівень 3 — видалення за критерієм (3 курс і народжені влітку)")
    removed = tree.delete_if(is_target)
    print(f"Видалено: {removed}")
    print("Після видалення:")
    tree.print_table_inorder()
    print()

def build_tree():
    t = BinaryTree()
    students = [
        Student("Іванов", "Олег", 2, 1025, "2004-01-15"),
        Student("Петренко", "Ірина", 3, 1003, "2003-06-21"),
        Student("Сидоренко", "Андрій", 1, 1111, "2005-12-02"),
        Student("Коваленко", "Марія", 3, 1050, "2003-08-05"),
        Student("Данилюк", "Оксана", 4, 1099, "2002-03-11"),
        Student("Шевченко", "Тарас", 3, 1010, "2003-07-30"),
        Student("Мельник", "Олена", 5, 1200, "2001-11-19"),
        Student("Романюк", "Віктор", 2, 1033, "2004-05-09"),
        Student("Бондар", "Ігор", 3, 1077, "2003-02-14"),
        Student("Лисенко", "Анна", 3, 1088, "2003-09-01")
    ]
    for s in students:
        t.insert(s)
    return t

if __name__ == "__main__":
    tree = build_tree()
    demo_level1(tree)
    demo_level2(tree)
    demo_level3(tree)