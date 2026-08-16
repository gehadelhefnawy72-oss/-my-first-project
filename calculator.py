print("اختار العملية:")
print("1. جمع")
print("2. طرح")
print("3. ضرب")
print("4. قسمة")

choice = input("اختيارك: ")
num1 = float(input("ادخل الرقم الأول: "))
num2 = float(input("ادخل الرقم الثاني: "))
if choice == "1":
    result = num1 + num2
    print("الناتج:", result)
elif choice == "2":
    result = num1 - num2
    print("الناتج:", result)
elif choice == "3":
    result = num1 * num2
    print("الناتج:", result)
elif choice == "4":
    if num2 == 0:
        print("خطأ: مينفعش تقسم على صفر")
    else:
        result = num1 / num2
        print("الناتج:", result)
else:
    print("اختيار غير صحيح")
