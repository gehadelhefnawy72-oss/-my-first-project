from googletrans import Translator

translator = Translator()

text = input("اكتب الجملة اللي عايز تترجمها: ")
print("اختار اللغة المطلوبة:")
print("1. English")
print("2. عربي")
print("3. Hindi")
print("4. Chinese")
print("5. Greek")

choice = input("اختيارك: ")

languages = {"1": "en", "2": "ar", "3": "hi", "4": "zh-cn", "5": "el"}
target_lang = languages.get(choice)

if target_lang:
    result = translator.translate(text, dest=target_lang)
    print("الترجمة:", result.text)
else:
    print("اختيار غير صحيح")
