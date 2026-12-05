
tasks = []

def add_task():
    title = input("أدخل اسم المهمة الجديدة: ")
    if title.strip():
        tasks.append({"title": title, "done": False})
        print("تمت إضافة المهمة بنجاح.")
    else:
        print("لا يمكن إضافة مهمة فارغة.")

def show_tasks():
    if not tasks:
        print("قائمة المهام فارغة حالياً.")
        return
        
    print("--- قائمة المهام ---")
    for index, task in enumerate(tasks, start=1):
        if task["done"] == True:
            status = "[x]"
        else:
            status = "[ ]"
        print(f"{index}. {status} {task['title']}")
    print("--------------------")

def complete_task():
    if not tasks:
        print("قائمة المهام فارغة، أضف مهمة أولاً.")
        return
        
    show_tasks()
    try:
        num = int(input("أدخل رقم المهمة التي تريد إنهاءها: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("تم إنهاء المهمة بنجاح.")
        else:
            print("رقم المهمة غير موجود في القائمة.")
    except ValueError:
        print("خطأ: يجب إدخال رقم صحيح.")

def delete_task():
    if not tasks:
        print("قائمة المهام فارغة، لا يوجد شيء لحذفه.")
        return
        
    show_tasks()
    try:
        num = int(input("أدخل رقم المهمة التي تريد حذفها: "))
        if 1 <= num <= len(tasks):
            deleted_task = tasks.pop(num - 1)
            print(f"تم حذف المهمة: {deleted_task['title']}")
        else:
            print("رقم المهمة غير موجود في القائمة.")
    except ValueError:
        print("خطأ: يجب إدخال رقم صحيح.")

def main():
    while True:
        print("\n--- تطبيق إدارة المهام ---")
        print("1) إضافة مهمة")
        print("2) عرض المهام")
        print("3) إنهاء مهمة")
        print("4) حذف مهمة")
        print("5) خروج")
        
        choice = input("اختر رقماً (1-5): ")
        
        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("مع السلامة!")
            break
        else:
            print("اختيار غير صحيح، يرجى إدخال رقم من 1 إلى 5.")

if __name__ == "__main__":
    main()
