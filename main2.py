# Зчитуємо день, місяць і рік (дві останні цифри)
day = int(input("Enter day:"))
month = int(input("Enter month:"))
year = int(input("Enter last two digits of year:"))

# Перевірка умови
if day*month == year:
    print ("The date is magic!")
else:
    print ("The date is not magic.")   