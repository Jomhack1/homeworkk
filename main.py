#Получение данных от пользователя:
day= (input("Введите день рождения: "))
month = (input("Введите месяц рождения: "))

if not day.isdigit() or not month.isdigit():
    print("Ошибка:Введите день и месяц числами")
else:
    day = int(day)
    month = int(month)
    #Ограничения
    if(month <1 or month > 12):
      print("Месяц должен быть от 1 до 12")
    elif (day < 1):
      print(f"День указан неправильно: {day}")
    elif (month == 2 and day > 28):
      print("Февраль до 28 числа")
    elif (month == 4 or month == 6 or month == 9 or month == 11)  and day > 30:
      print("Этот месяц имеет только 30 дней. Попробуйте еще раз")
    elif day > 31:
      print("В месяце не может быть больше 31 дня")

    else:

     if (day >= 21 and month == 3) or (day <= 20 and month == 4):
       print("Овен")
     elif (day >= 21 and month == 4) or (day <= 21 and month == 5):
       print("Телец")
     elif (day >= 22 and month == 5) or (day <= 21 and month == 6):
       print("Близнецы")
     elif (day >= 22 and month == 6) or (day <= 22 and month == 7):
       print("Рак")
     elif (day >= 23 and month == 7) or (day <= 21 and month == 8):
       print("Лев")
     elif (day >= 22 and month == 8) or (day <= 23 and month == 9):
       print("Дева")
     elif (day >= 24 and month == 9) or (day <= 23 and month == 10):
       print("Весы")
     elif (day >= 24 and month == 10) or (day <= 22 and month == 11):
       print("Скорпион")
     elif (day >= 23 and month == 11) or (day <= 22 and month == 12):
       print("Стрелец")
     elif (day >= 23 and month == 12) or (day <= 20 and month == 1):
       print("Козерог")
     elif (day >= 21 and month == 1) or (day <= 19 and month == 2):
       print("Водолей")
     elif (day >= 20 and month == 2) or (day <= 20 and month == 3):
       print("Рыбы")

