# 1. Создать в текстовом редакторе файл "people.txt".
# Скопировать в файл следующие строки:
# Вася
# Петя
# Женя
# Влад
# # Вывести в консоль эти строки ИЗ ФАЙЛА, но пронумеровать:
# 1. Вася
# 2. Петя
# 3. Женя
# 4. Влад
import random

from matplotlib.font_manager import list_fonts


# with open("people.txt", encoding="utf-8") as file:
#     for line in enumerate(file, 1):
#         print(f"{line[0]}. {line[1].strip()}")



# Задача 2
# 2. Использовать файл "people.txt" из первого задания. Создать файл "ages.txt".
# Записать в него возраста людей:
# 14
# 18
# 19
# 13
# Вывести в консоль имя человека и его возраст через тире:
# Вася - 14 лет
# Петя - 18 лет
# ...
# Влад - 13 лет

# line = ["14\n", "18\n", "19\n", "13\n"]
# with open('ages.txt', 'w', encoding="utf-8") as file1:
#     file1.writelines(line)
#
# with open('people.txt', 'r', encoding="utf-8") as file, open('ages.txt', 'r', encoding="utf-8") as file1:
#     peop = file.readlines()
#     ag = file1.readlines()
#     for i in range(len(peop)):
#         print(f"{peop[i].strip()} - {ag[i].strip()} лет")


# 3. Считать из консоли информацию о нескольких машинах(спросить у пользователя сколько их будет).
# Информация: МАРКА, ЦВЕТ, ГОД ВЫПУСКА
# Записать в файл "cars.txt" информацию о каждой машине каждую с новой строки:
# Porshe белый 2021
# AUDI черный 2019
# ...

# with open("cars.txt", "w", encoding="utf-8") as file:
#     for i in range(int(input())):
#         print(*input().split(), file=file)


# 4. Дан файл "hobbies.txt":
# Вася футбол
# Петя баскетбол
# Женя стрельба
# Катя плаванье
# Рома футбол
# Ева шахматы
# Римма баскетбол
# 1) Вывести в консоль имена тех детей, которые занимаются футболом.
# 2) Вывести количество человек в каждой секции, секции расположить в алфавитном порядке
# finds = input()
# with open("hobbies.txt", encoding="utf-8") as file:
#     a = [line.strip().split() for line in file.readlines()]
#     dic = {el[1]: [] for el in a}
#     for name, sport in a:
#         dic[sport].append(name)
#     print(f"занимаются({finds}): {", ".join(dic[finds])}")
#     for sport in sorted(dic):
#         print(sport, len(dic[sport]))



# 5. Дан файл с упеваемостью учащихся "marks.txt":
# Василий 3 4 5 4 3 5
# Петр 2 3 4 5 2 4 5
# Анна 3 2 4 5 4 3 2
# Валерия 2 3 1 2 3 4 5
# Роман 3 2 4 5 1 3
# #
# Вывести на экран:
# 1) Средний балл каждого ученика
# 2) Учеников, у которых нет 2
# 3) Ученика с самым высоким средним баллом
# 4) Учеников, у которых больше всего 5

# with open("marks.txt", encoding="utf-8") as file:
#     a = [line.strip().split() for line in file.readlines()]
#     dic = {line[0]: list(map(int, line[1:])) for line in a}
#     without2 = []
#     max_grade = max(dic.values(), key=lambda x: sum(x) / len(x))
#     max_grade_students = []
#     grade5 = 0
#     for key, value in dic.items():
#         print(f"{key} средний балл: {round(sum(value) / len(value), 2)}")
#         if 2 not in value:
#             without2.append(key)
#         if dic[key] == max_grade: #TODO: исправить для учеников(исправил)
#             max_grade_students.append(key)
#         count5student = value.count(5)
#         if count5student > grade5:
#             grade5 = count5student
#
#     people_5 = [key for key, value in dic.items() if value.count(5) == grade5]
#
#     print(f"\nУченики, у которых нет 2: {", ".join(without2)}")
#     print(f"Ученик с самым высоким сред рейтингом: {", ".join(max_grade_students)}")
#     print(f"Ученики, у которых больше всего 5: {", ".join(people_5)}")


# Задача 6
# (КОЛ-ВО ТЕМПЕРАТУРЫ ДЛЯ МЕСЯЦА МОЖЕТ БЫТЬ РАЗНОЕ)
# подсказка: сделать масштабируемое решение(представим, что сезонов больше)
# записать в новый файл:
# 1. средняя темп каждого месяца по порядку
# 2. сред темп каждого сезона
# 3. самый холод и самый тёплый месяц
# 4. самый резкий скачок температуры между месяцами(в выводе 2 месяца на основе средней температуры)

# def from_file_to_dict(file:str ) -> dict:
#     with open(file, "r", encoding="utf-8") as seas_temp:
#         read_file = {line.strip().split()[0]: list(map(int, line.strip().split()[1:])) for line in seas_temp.readlines()}
#         return read_file
#
#
# def get_aver_temp_dict(seasons:dict) -> dict:
#     dict_aver_month = {}
#     for file in seasons.keys():
#         for month, temps in from_file_to_dict(file).items():
#             dict_aver_month[month] = round(sum(temps) / len(temps), 2)
#     return dict_aver_month
#
#
#
# def aver_temp_of_season(seasons):
#     cnt = 0
#     sum_ = 0
#     cnt_season = {ind: val for ind, val in enumerate(seasons.values(), 1)}
#     cnt_for_season = 0
#     av_months = []
#     for value in get_aver_temp_dict(seasons).values():
#         cnt += 1
#         sum_ += value
#         if cnt == 3:
#             cnt_for_season += 1
#             av_months.append((cnt_season[cnt_for_season], round(sum_ / cnt, 2)))
#             cnt, sum_ = 0, 0
#     return av_months
#
#
# def coldest_hot_month(seasons):
#     return [(val, ke) for ke, val in get_aver_temp_dict(seasons).items()]
#
#
# def most_difference(month_dict):
#     l = [(key, value)for key, value in month_dict.items()]
#     dif = [(l[i][0], l[i + 1][0], round(abs(abs(l[i][1]) - abs(l[i + 1][1])), 2)) for i in range(len(l) - 1)]
#     max_dif = max(dif, key=lambda x: x[-1])
#     return max_dif
#
#
# seasons_dict = {"winter.txt": "Зима", "spring.txt": "Весна", "summer.txt": "Лето", "autumn.txt": "Осень"}
#
# with open("weather.txt", "w", encoding="utf-8") as file:
#     aver_temp_dict = get_aver_temp_dict(seasons_dict)
#     for month, av in aver_temp_dict.items():
#             print(f"Средняя температура месяца {month} = {av} градусов", file=file)
#     file.write("\n")
#
#     for season, value in aver_temp_of_season(seasons_dict):
#         print(f"Средняя температура сезона {season} = {value} градусов", file=file)
#     file.write("\n")
#
#     lst = coldest_hot_month(seasons_dict)
#     print(f"Самый холодный месяц {min(lst)[1]} = {min(lst)[0]} градусов", file=file)
#     print(f"Самый жаркий месяц {max(lst)[1]} = {max(lst)[0]} градусов", file=file)
#
#     difference = most_difference(aver_temp_dict)
#     print(f"Максимальная разница температур между месяцами - {difference[0]} и {difference[1]} = {difference[2]} градусов", file=file)


# 7. Сгенерировать три файла с рандомными матрицами "matrix1.txt", "matrix2.txt", "matrix3.txt".
# Размер первой матрицы - 5 * 5
# Второй - 10 * 10
# Третьей - 20 * 20
# Организовать ОПТИМАЛЬНЫЙ генератор файлов.
# Количество файлов должно быть вынесено в переменную, чтобы в любой момент можно было изменить кол-во файлов.
# Диапазон рандомных чисел тоже вынесен в переменные. Размеры матриц тоже должны быть вынесены в список.

# from random import randint
#
#
# def rand_matrix(size, start, stop):
#     mat = [[randint(start, stop) for __ in range(size)] for _ in range(size)]
#     return mat
#
#
# def sum_all_elements(matrice):
#     lst = sum([sum(line) for line in matrice])
#     return lst
#
#
# def sum_every_line(matrice):
#     lst = [sum(line) for line in matrice]
#     return lst
#
#
# def sum_every_column(matrice, size):
#     lst = []
#     for j in range(size):
#         cnt = 0
#         for i in range(size):
#             cnt += matrice[i][j]
#         lst.append(cnt)
#     return lst
#
#
# def max_elem(matrice):
#     lst = max([max(line) for line in matrice])
#     return lst
#
#
# def min_elem(matrice):
#     lst = min([min(line) for line in matrice])
#     return lst
#
# def write_to_file(matrix, matrix_name):
#     with open(matrix_name, "w", encoding="utf-8") as file:
#         for row in matrix:
#             print("\t".join(map(str, row)), file=file)
#         file.write("\n")
#
#         print(f"Сумма всех элементов = {sum_all_elements(matrix)}", file=file)
#         for num, el in enumerate(sum_every_line(matrix), 1):
#             print(f"Сумма строки {num} = {el}", file=file)
#         file.write("\n")
#         for num, el in enumerate(sum_every_column(matrix, len(matrix)), 1):
#             print(f"Сумма столбца {num} = {el}", file=file)
#         file.write("\n")
#         print(f"Максимальный элемент = {max_elem(matrix)}", file=file)
#
#         print(f"Минимальный элемент = {min_elem(matrix)}", file=file)
#
#
# number_of_matrices = int(input("Введите кол-во матриц: "))
# start_range, end_range = int(input("начальное значение чисел матрицы: ")), int(input("Конечное значение чисел матрицы: "))
#
# size_matrix = 5
# for i in range(number_of_matrices):
#     matrix = rand_matrix(size_matrix, start_range, end_range)
#     matrix_name = f"matrix{i+1}.txt"
#     write_to_file(matrix, matrix_name)
#     size_matrix *= 2


# 7.1. Поработать со сгенерированными в предыдущем задании матрицами. Для каждой матрицы написать:
# 1) Сумму всех элементов
# 2) Сумму каждой строки (1-Я строка - x, 2-я строка - x1)
# 3) Сумму каждого столбца
# 4) Максимальный элемент
# 5) Минимальный элемент
# (дозаписывать вниз файла матрицы)
# каждый пункт отдельной функцией








# 8.1 Написать программу для генерации файлика(задаем месяц и день недели(расчёт дней в мес сам))
# (в качестве кол-ва часов генерировать рандомное число от 0 до 5).

# from random import randint
# from datetime import date, timedelta
#
#
#
# def gen_file(name, start, end):
#     eng_to_rus = {"Monday": "Понедельник", "Tuesday": "Вторник", "Wednesday": "Среда", "Thursday": "Четверг",
#                   "Friday": "Пятница", "Saturday": "Суббота", "Sunday": "Воскресенье"}
#     current = start
#     with open(name, "w", encoding="utf-8") as file:
#         while current < end:
#             file.write(f"{eng_to_rus[current.strftime("%A")]} {current.strftime("%Y.%m.%d")} {randint(0, 5)} час\n")
#             current += timedelta(days=1)
#         file.write(f"{eng_to_rus[current.strftime("%A")]} {current.strftime("%Y.%m.%d")} {randint(0, 5)} час")
#
#
# start_day = date(2026, 1, 1)
# end_day = date(2026, 1, 31)
# gen_file("8.1.txt", start_day, end_day)



# 8. Создать текстовый файл "trainings.txt":
# Проанализировать файл и вывести статистику:
# 1. Общее число часов тренировок
# 2. Суммарное кол-во тренировок для каждого дня недели #TODO за понедель .... вторник.... (исправил)
# 3. Среднее кол-во часов в каждый день недели #TODO (исправил)
# 4. Самый продуктивный день недели #TODO (исправил)
# 6. "Дни лени" (когда 0 часов)
# 7. самая непродуктивная неделя(кол-во часов тренировок в неделю / число дней в неделе)(неделя с число по число)


# def from_f_to_list(name):
#     with open(name, "r", encoding="utf-8") as file:
#         a = [line.rstrip().split() for line in file.readlines()]
#         return a
#
# def hours_in_day_week(name_fil):
#     lines = from_f_to_list(name_fil)
#     day_week = {"Понедельник": [0, 0], "Вторник": [0, 0], "Среда": [0, 0], "Четверг": [0, 0], "Пятница": [0, 0], "Суббота": [0, 0], "Воскресенье": [0, 0]}
#     for line in lines:
#         day_week[line[0]][0] += int(line[-2]) # добавляем количество часов
#         day_week[line[0]][1] += 1 # добавляем день
#     return day_week
#
# def total_train_hours(name_list):
#     return sum([int(el[-2]) for el in from_f_to_list(name_list)])
#
#
# def efficient_day(dict_):
#     return max([(round(vlue[0]/vlue[1], 2), key) for key, vlue in dict_.items()])
#
#
# def lazy_days(name_list): #TODO генератор
#     laz_day = []
#     for el in from_f_to_list(name_list):
#         if int(el[-2]) == 0:
#             laz_day.append(" ".join(el))
#     return laz_day
#
#
# def bad_week(name_list):
#     score = 0
#     days_in_week = 0
#     lst = []
#     from_date = ""
#     lines = from_f_to_list(name_list)
#     for line in lines:
#         day_week = line[0]
#         score += int(line[-2])
#         days_in_week += 1
#         if day_week == "Понедельник":
#             from_date = line[-3]
#         if day_week == "Воскресенье" or line == lines[-1]:
#             to_date = line[-3]
#             lst.append((round((score / days_in_week), 2), from_date, to_date))
#             score = 0
#             days_in_week = 0
#     bad = min(lst)
#     return f"Самая непродуктивная неделя с {bad[1]} по {bad[2]} = {bad[0]} часов"
#
# name_file = "trainings.txt"
# print(f"Общее кол-во часов тренировок = {total_train_hours(name_file)}")
# print()
#
# for line in lazy_days(name_file):
#     print(f"День лени - {line}")
#
# print(bad_week(name_file))
# print()
#
# hours_in_day_week_dict = hours_in_day_week(name_file)
#
# for key, value in hours_in_day_week_dict.items():
#     print(f"Суммарное количество часов в день недели: {key} = {value[0]} час")
#     print(f"Среднее количество часов в день недели: {key} = {round(value[0] / value[1], 2)} час")
# print()
# productive_day = efficient_day(hours_in_day_week_dict)
# print(f"Самый продуктивный день = {productive_day[1]}, {productive_day[0]} час в среднем")



# 9. Мини-проект «База данных». Варианты задания:
# 1) Сотрудники
# 2) Автомобиль
# 3) Магазины
# 4) Товары в магазине
# в строке сотрудника должен быть id
# программа должна быть как консольное приложение
# нужно ввести файл с каким работаю
# появляется меню с пунктами - 0 выйти 1 - и т.д.
# в пунктах где нужен доп ввод данных - запрашиваем и вводим

# Реализовать "базу данных", основанную на файлах, для хранения информации по одной из выбранных тем.
# Программа должно предоставлять следующие функции для работы:
# - Вывести на экран всю базу в виде таблицы
# - Добавить новую запись в базу
# - Удалить запись из базы по любому ключу
# - Найти запись по любому ключу
# - Редактировать любую запись по любому ключу
# - Поиск максимального/минимального в контексте задания
# - Сортировка по любому ключу

# from tabulate import tabulate
# from random import choice
#
#
#
# def load_employees_from_txt(filename):
#     employees = []
#     with open(filename, 'r', encoding='utf-8') as file:
#         for line in file:
#             employees.append(eval(line))
#     return employees
#
# loaded_employees = load_employees_from_txt(input("Введите имя файла для работы: "))
#
# print("\nПриложение для просмотра сотрудников приветствует вас!")
# while True:
#     print("\nВыберите действие: ")
#     print("\n1. Посмотреть всех сотрудников")
#     print("2. Добавить сотрудника")
#     print("3. Удалить сотрудника/ов")
#     print("4. Найти сотрудника/ов по ключу")
#     print("5. Редактировать сотрудника")
#     print("6. Найти min или max")
#     print("7. Отсортировать по ключу")
#     print("0. Завершить работу")
#
#     users_choice = int(input("\nВыберите действие: "))
#
#     if users_choice > 7 or users_choice < 0:
#         print("Выберите только доступные цифры из списка")
#
#     elif users_choice == 0:
#         break
#     elif users_choice == 1:
#
#         print("\nСПИСОК СОТРУДНИКОВ\n")
#         headers = loaded_employees[0].keys()
#         rows = [list(line.values()) for line in loaded_employees]
#         print(tabulate(rows, headers=headers, tablefmt="simple"))
#
#     elif users_choice == 2: #TODO добавлять сразу в файл по факту
#         symbols = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!#$%&"
#         gen_id = "".join([choice(symbols) for j in range(16)])
#         gen_id_man = "".join([choice(symbols) for j in range(16)])
#         new = {'employee_id': gen_id, 'first_name': input("Введите имя сотрудника для добавления: "),
#                'last_name': input("Введите фамилию сотрудника: "), 'age': int(input("Введите возраст: ")),
#                'job_title': input("Введите должность: "), 'department': input("Введите отдел: "),
#                'experience_years': int(input("Введите опыт сотрудника(лет): ")), 'salary': int(input("Зарплата в рублях: ")),
#                'email': input("Email: "), 'hire_date': input("Дата приёма на работу(dd-mm-yy): "),
#                'level': input("Уровень квалификации(L1 - L10): "), 'location': input("Местоположение офиса: "),
#                'manager_id': gen_id_man, 'performance_rating': float(input("Оценка эффективности от 1 до 5: ")),
#                'status': input("Статус сотрудника(Active or Inactive): ")}
#
#         loaded_employees.append(new)
#         print("\nСотрудник успешно добавлен")
#
#
#     elif users_choice == 3: #TODO
#         users_delete_key = input("Введите ключ для удаления из базы: ")
#         users_delete_val = input("Введите значение(критерий) для удаления: ")
#         cnt = 0
#         for line in loaded_employees.copy():
#             if str(line[users_delete_key]) == str(users_delete_val):
#                 cnt += 1
#                 loaded_employees.remove(line)
#         if cnt == 0:
#             print("Не удалось никого удалить по данному критерию")
#         else:
#             print("Записи успешно удалены")
#
#
#     elif users_choice == 4:
#         users_find_key = input("Введите ключ для поиска сотрудника: ")
#         users_find_val = input("Введите значение(критерий) ключа: ")
#         cnt = 0
#         headers = loaded_employees[0].keys()
#         rows = []
#         for line in loaded_employees.copy():
#             try:
#                 if str(line[users_find_key]) == str(users_find_val):
#                     cnt += 1
#                     rows.append(list(line.values()))
#             except:
#                 print("Попробуйте заново")
#                 break
#         if cnt == 0:
#             print("Не удалось никого удалить по данному критерию")
#         else:
#             print("\nСписок найденных сотрудников\n")
#             print(tabulate(rows, headers=headers, tablefmt="simple"))
#
#
#     elif users_choice == 5:
#         users_find_key = input("Введите ключ для редактирования сотрудника: ")
#         users_find_val = input("Введите значение(критерий) ключа: ")
#         cnt = 0
#         for line in loaded_employees.copy():
#             try:
#                 if str(line[users_find_key]) == str(users_find_val):
#                     cnt += 1
#                     key_to_change = input("Какой ключ хотите изменить у данного сотрудника: ")
#                     if type(line[users_find_key]) == int or float:
#                         new_value = int(input("На какое значение хотите изменить? "))
#                         line[key_to_change] = new_value
#                     else:
#                         new_value = input("На какое значение хотите изменить? ")
#                         line[key_to_change] = new_value
#             except:
#                 print("Попробуйте заново")
#                 break
#         if cnt == 0:
#             print("Не удалось никого найти по данному критерию")
#         else:
#             print("Успешно изменено")
#
#     elif users_choice == 6: #TODO не работает
#         users_find_key = input("Введите ключ для поиска: ")
#         users_find_val = input("Найти min или max? ")
#         lst = []
#         for line in loaded_employees.copy():
#             if users_find_key in line:
#                 try:
#                     if "max" in users_find_val:
#                         max_employee = max(loaded_employees, key=lambda x: x[users_find_key])
#                         if line[users_find_key] == max_employee[users_find_key]:
#                             lst.append(line)
#                     elif "min" in users_find_val:
#                         min_employee = min(loaded_employees, key=lambda x: x[users_find_key])
#                         if line[users_find_key] == min_employee[users_find_key]:
#                             lst.append(line)
#                 except:
#                     print("Попробуйте заново")
#                     break
#             else:
#                 print("Нет такого ключа")
#                 break
#
#         if lst:
#             print("Найдено")
#             headers = loaded_employees[0].keys()
#             rows = [list(line.values()) for line in lst]
#             print(tabulate(rows, headers=headers, tablefmt="simple"))
#         else:
#             print("Не найдено")
#
#
#     elif users_choice == 7:
#         users_find_key = input("Введите ключ для сортировки: ")
#         users_find_val = input("Сортировка от min или от max? ")
#         for line in loaded_employees.copy():
#             if users_find_key in line:
#                 try:
#                     if "max" in users_find_val:
#                         loaded_employees.sort(key=lambda x: x[users_find_key], reverse=True)
#                     elif "min" in users_find_val:
#                         loaded_employees.sort(key=lambda x: x[users_find_key])
#                 except:
#                     print("Попробуйте заново")
#                     break
#             else:
#                 print("Нет такого ключа")
#
#         print("Отсортировано")


# 1. Посмотреть всех сотрудников
# 2. Добавить сотрудника
# 3. Удалить сотрудника по id
# 4 Удалить сотрудников по диапазону зп
# 5. Найти сотрудника/ов по должности и опыту(от какого опыта)
# 6. Редактировать сотрудника по id
# 7. Найти сотрудников с макс длинным раб днём
# 8 Найти сред зп по должности
# 9. Отсортировать в файле по (фамилии имени)
# 10. Индексировать запр по опыту работу (от какого опыта) найти всех и добавить к зп x %
# 11. Сделать массовую смену должности
# 12. Заменить график у сотрудников на гибридном формате(какой новый график)
# 13. Проиндексировать id работников
# 14. Посчитать затраты на сотрудника по должности x за y лет
# 15. Отсортировать в файле в порядке убывания(по графику) и по возрастанию(длительность) (сортировка по 2-м ключам, 2-я применяется как кортеж
# 0. Завершить работу


def load_employees_from_txt(filename: str) -> list:
    with open(filename, 'r', encoding='utf-8') as file:
        employees = [line.split() for line in file.readlines()[1:]]
    return employees


def write_list_to_file(lis_of_employees):
    global cols
    with open(name_of_file, "w", encoding="utf-8") as file:
        file.write(cols)
        for line in lis_of_employees:
            file.write("\n" + " ".join(line))


def watch_all_people(list_of_employees: list):
    for line in list_of_employees:
        print("\t".join(line))


def max_id_from_file(list_of_employees: list):
    return max([int(line[0]) for line in list_of_employees])


def action_output(lst1, lst2, correct, incorrect):
    if len(lst1) != len(lst2):
        return correct
    return incorrect


def delete_people(lis_of_employees: list):
    global name_of_file
    number = input(f"Выберите id сотрудника из списка для удаления: ")
    lst_to_file = [line for line in lis_of_employees if number != line[0]]
    write_list_to_file(lst_to_file)
    print(action_output(lis_of_employees, lst_to_file, "Сотрудник удалён", "Сотрудник не найден"))


def add_people(lis_of_employees: list):
    global name_of_file
    employee = [input(f"Введите {el} сотрудника: ") + " " for el in lis_of_employees[0]]
    new_id = str(max_id_from_file(lis_of_employees) + 1)
    with open(name_of_file, "a", encoding="utf-8") as file:
        file.writelines(["\n", f"{new_id} "] + employee)
    return f"Сотрудник добавлен"


def delete_people_range_of_salary(lis_of_employees: list):
    global name_of_file
    number_from, number_to = input("Введите начальное значение диапазона зарплаты: "), input(
        "Введите конечное значение диапазона зарплаты: ")
    lst_to_file = [line for line in lis_of_employees if not (int(number_from) <= int(line[-6]) <= int(number_to))]
    write_list_to_file(lst_to_file)
    print(action_output(lis_of_employees, lst_to_file, "Сотрудник/и удален/ы", "Сотрудник не найден"))


def find_from_position_and_experience(list_of_employees: list):
    position, experience = input("Введите название должности: "), input("Введите минимальное значение опыта: ")
    for line in list_of_employees:
        if " ".join(line[3:-6]) == position and int(line[-4]) >= int(experience):
            print(" ".join(line))


def edit_people(lis_of_employees: list):
    global name_of_file
    employee_id = input("Введите id сотрудника для редактирование: ")
    name_to_edit = input("Что хотите редактировать у сотрудника? ")
    new_val = input("Введите новое значение: ")
    cnt = 0
    dic = {val: ind for ind, val in enumerate(cols.split())}
    print(dic)
    for line in lis_of_employees:
        if employee_id == line[0]:
            cnt += 1
            lis_of_employees[lis_of_employees.index(line)][dic[name_to_edit]] = new_val
    write_list_to_file(lis_of_employees)
    return f"Сотрудник изменён" if cnt > 0 else f"Не было произведено изменений"


def find_employee_max_workday(list_of_employees: list):
    lst = [line for line in list_of_employees if line == max(list_of_employees, key=lambda x: int(x[-1]))]
    print(cols)
    for line in lst:
        print(" ".join(line))


def find_employee_aver_salary_position(list_of_employees: list):
    position = input("Введите позицию для просмотра средней зарплаты: ")
    lst = {line[3]: [0, 0] for line in list_of_employees}
    for line in list_of_employees[1:]:
        lst[line[3]][0] += 1 # добавляем количество людей с должностью
        lst[line[3]][1] += int(line[-6]) # добавляем зарплату
    print(f"Средняя зарплата по должности {position} = {round(lst[position][1] / lst[position][0], 2)} руб")


def sort_people(lis_of_employees: list):
    name_or_surname_to_sort = input("Отсортировать по имени или по фамилии?: ")
    dic = {"по фамилии": 2, "по имени": 1}
    lis_of_employees.sort(key=lambda x: x[dic[name_or_surname_to_sort]])
    write_list_to_file(lis_of_employees)
    print("Отсортировано")


def index_salary(lis_of_employees: list):
    experience_from: int = int(input("Введите начальное значение опыта работа: "))
    indexation: float = float(input("На сколько процентов увеличить зарплату? "))

    for line in lis_of_employees:
        if experience_from <= int(line[-4]):
            new_value = int(line[-6]) * (1 + 0.01 * indexation)
            lis_of_employees[lis_of_employees.index(line)][-6] = str(int(new_value))

    write_list_to_file(lis_of_employees)
    return f"Индексация выполнена"


def index_id(lis_of_employees: list):
    lis_of_employees.sort(key=lambda x: int(x[0]))
    for ind, line in enumerate(lis_of_employees, 1):
        line[0] = str(ind)
    write_list_to_file(lis_of_employees)
    print("Проиндексировано")


def change_position(lis_of_employees: list):
    old_pos = input("Какую должность хотите изменить? ")
    new_pos = input("На какую должность хотите изменить? ")
    for line in lis_of_employees:
        if " ".join(line[3:-6]) == old_pos:
            lis_of_employees[lis_of_employees.index(line)][line.index(" ".join(line[3:-6]))] = new_pos #TODO избыточный индекс второй
    write_list_to_file(lis_of_employees)


def change_schedule_hybrid(lis_of_employees: list):
    new_shedule = input("На какой график хотите поменять? ")
    for line in lis_of_employees:
        if line[-3] == "гибрид":
            lis_of_employees[lis_of_employees.index(line)][-2] = new_shedule
    write_list_to_file(lis_of_employees)


def count_costs(lis_of_employees: list):
    job = input("Введите должность сотрудника/ов: ")
    years = int(input("Введите количество лет: "))
    cnt_list = sum([int(line[-6]) * years for line in lis_of_employees if " ".join(line[3:-6]) == job])
    print(f"Затраты на сотрудника/ов с должностью {job} за {years} лет = {cnt_list} рублей")


def sort_reverse(lis_of_employees: list):
    lis_of_employees.sort(key=lambda x: (x[-3], -int(x[-1])), reverse=True)
    write_list_to_file(lis_of_employees)
    print("Отсортировано")


def print_menu():
    print("\nВыберите действие: ")
    print("\n1. Посмотреть всех сотрудников")
    print("2. Добавить сотрудника")
    print("3. Удалить сотрудника по id")
    print("4. Удалить сотрудников по диапазону зарплаты")
    print("5. Найти сотрудника/ов по должности и опыту")
    print("6. Редактировать сотрудника по id")
    print("7. Найти сотрудников с макс длинным раб днём")
    print("8. Найти сред зп по должности")
    print("9. Отсортировать в файле по (фамилии имени)")
    print("10. Индексировать зарплату по опыту работы (от какого опыта) найти всех и добавить к зп x %")
    print("11. Выполнить массовую смену должности")
    print("12. Заменить график сотрудников на гибридном формате")
    print("13. Проиндексировать работников")
    print("14. Посчитать затраты на сотрудника по должности x за y лет")
    print("0. Завершить работу")
    return 0, 15


name_of_file = "empl.txt" #input("Введите имя файла для работы: ")
cols = "id имя фамилия должность зарплата возраст опыт график формат длительность"
loaded_employees_list = load_employees_from_txt(name_of_file)


print("\nПриложение для просмотра сотрудников приветствует вас!")
while True:
    cnt_menu = print_menu()

    dict_functions = {1: watch_all_people, 2: add_people, 3: delete_people, 4: delete_people_range_of_salary,
                      5: find_from_position_and_experience, 6: edit_people, 7: find_employee_max_workday,
                      8: find_employee_aver_salary_position, 9: sort_people, 10: index_salary, 11: change_position,
                      12: change_schedule_hybrid, 13: index_id, 14: count_costs, 15: sort_reverse}

    # TODO Доработать оставшиеся пункты под 731 строку, всё протестировать(исправил)
    dict_functions[int(input("\nВыберите действие: "))](loaded_employees_list)



