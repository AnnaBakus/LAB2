# Заздалегіть визначений пароль
correct_password = "starlink"

# Зчитуємо введений користувачем пароль
user_password = input("Введіть пароль:")

# Перевірка умови
if user_password == correct_password:
    print("Password accepted.")
else:
    print("Sorry, that is the wrong password.")  