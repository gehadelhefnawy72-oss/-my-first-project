tasks = []
while True:
    print("\n=== مدير المهام ===")
    print("1. إضافة مهمة")
    print("2. عرض المهام")
    print("3. حذف مهمة")
    print("4. خروج")
    choice = input("اختيارك: ")
  if choice == "1":
        task = input("اكتب المهمة: ")
        tasks.append(task)
        print("تمت الإضافة!")
    elif choice == "2":
        if len(tasks) == 0:
            print("لا توجد مهام")
        else:
            for i in range(len(tasks)):
                print(i + 1, "-", tasks[i])
    elif choice == "3":
        if len(tasks) == 0:
            print("لا توجد مهام لحذفها")
        else:
            for i in range(len(tasks)):
                print(i + 1, "-", tasks[i])
            num = int(input("اكتب رقم المهمة اللي عايز تحذفها: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print("تم حذف:", removed)
            else:
                print("رقم غير صحيح")
    elif choice == "4":
        print("مع السلامة!")
        break
    else:
        print("اختيار غير صحيح")
