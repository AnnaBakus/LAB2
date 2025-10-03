# Координати прямокутника
x1 = int(input ("Введіть x1:"))
y1 = int(input ("Введіть y1:"))
x2 = int(input ("Введіть x2:"))
y2 = int(input ("Введіть y2:"))

# Координати точки
x = int(input ("Введіть x:"))
y = int(input ("Введіть y:"))

# Перевірка належності точки (x; y)
if x1 <= x <= x2 and y2 <= y <= y1:
    print ("Yes")
else:
    print ("No")   