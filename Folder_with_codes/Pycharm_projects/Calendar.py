from datetime import date
import calendar

month_length = 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31
key_array = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12)
name_month = ('Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль',
              'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь')


def print_month(month, year):
    idx = key_array.index(int(month))
    days = month_length[idx]
    wd = date(year, idx + 1, 1).weekday()
    if calendar.isleap(year) and idx == 1:
        days += 1

    nmonth = name_month[idx]
    print(f"{nmonth} {year}".center(20))
    print("Пн Вт Ср Чт Пт Сб Вс")
    print(" " * wd, end='')
    for day in range(days):
        wd = (wd + 1)
        eow = " " if wd % 7 else "\n"
        print(f"{day + 1:2}", end=eow)


x = input('Введи месяц:')
y = int(input('Введи год:'))
print_month(x, y)
