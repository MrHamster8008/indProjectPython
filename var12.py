'''Вариант 12  
Создать файл записей, в котором хранится информация о личном бюджете: дата 
транзакции, время транзакции, направление (приход / расход), категория (питание, 
транспорт, развлечения, зарплата, аванс, подарок и т.д.), сумма, контрагент (источник 
поступления средств или их получатель в зависимости от направления). 
Разработать и реализовать программу "Персональный бюджет", которая считывает 
исходную информацию и позволяет на основе неё создавать следующие отчёты: 
1 Список всех поступлений, отсортированный по дате по убыванию, за прошедшие N 
дней (N вводится пользователем). Для поступлений, пришедших в один день, 
использовать второй ключ сортировки — сумма (по убыванию). 
2 Список всех затрат заданной категории, отсортированный по следующему ключу: 
дата (по убыванию), контрагент (по возрастанию), сумма (по убыванию). 
3 Список всех затрат, которые были понесены в определённом временном промежутке 
за все даты (например, с 18.00 до 21.00), отсортированный по ключу: сумма (по 
убыванию), контрагент (по возрастанию). 
Создать базу транзакций, включающую не менее 25 записей и на основе неё сформировать 
все указанные списки. База должна содержать такие записи, чтобы во всех списках явно 
прослеживался заданный вид сортировки по всем ключам. Для сортировки записей 
использовать пирамидальную сортировку '''

#без библиотек, разбить, в файл дату, улучшить менюшку, дополнить файл исходный
from functions import *

while True:
    print("==========ПРОГРАММА ПЕРСОНАЛЬНЫЙ БЮДЖЕТ==========")
    choose = int(input("Выберите: ручной ввод или из файла(1 или 2) "))
    if choose == 1:
        f1 = open("indproject1.txt", "w", encoding='utf-8')
        transaction_num = int(input("Введите кол-во транзакций "))
        for i in range(transaction_num):
            add_transaction(f1)
        f1.close()
        break
    elif choose == 2:
        f1 = open("gotoviyfile.txt", "r", encoding='utf-8')
        f2 = open("indproject1.txt", "w", encoding='utf-8')
        f2.write(f1.read())
        f2.close()
        f1.close()
        break
    else:
        print("Неправильный ввод ")

f1 = open("indproject1.txt", "r", encoding='utf-8')
f1.seek(0)
if choose == 1:
    print("Введите сегодняшнюю дату:")
    today_day = fill_time("день ", 31, 1)
    today_month = fill_time("месяц ", 12, 1)
    today_year = fill_time("год ", 2100, 2000)
    today_date = (today_year, today_month, today_day)
else:
    date = f1.readline().strip()
    day, month, year = date.split('.')
    today_date = (int(year), int(month), int(day))
transactions = [()]
#1) поступления по дате по убыванию 2) категория 3)затраты промежуток времени
transactions = []
with open("indproject1.txt", "r", encoding='utf-8') as f1:
    for i in f1:
        i = i.strip()
        if i:
            parts = i.split()
            if len(parts) >= 6:
                transaction = {
                    'date': parts[0],
                    'time': parts[1],
                    'direct': parts[2],
                    'category': parts[3],
                    'summ': int(parts[4]),
                    'person': parts[5]
                }
                transactions.append(transaction)



while True:
    print("\n========= ОТЧЁТЫ ===========")
    print("1 - Поступления за N дней")
    print("    (сортировка: дата убыв., при одинаковой дате - сумма убыв.)")
    print("2 - Затраты по категории")
    print("    (сортировка: дата убыв., контрагент возр., сумма убыв.)")
    print("3 - Затраты в промежуток времени")
    print("    (сортировка: сумма убыв., контрагент возр.)")
    print("0 - Выход")
    choose = input("Выберите отчёт: ")
    
    if choose == '1':
        N = int(input("Введите количество дней: "))
        result = []
        for j in transactions:
            if j['direct'] == 'Приход':
                trans_date = parse_date(j['date'])
                diff = days_between(today_date, trans_date)
                if 0 <= diff <= N:
                    result.append(j)
        print(f"\nПоступления за последние {N} дней:")
        if not result:
            print("Нет поступлений за этот период")
        else:
            heapsort(result, key1)
            result.reverse()
            for j in result:
                print(f"{j['date']} {j['summ']} {j['person']}")
    
    elif choose == '2':
        cat = input("Введите категорию: ")
        result = []
        for j in transactions:
            if j['direct'] == 'Расход' and j['category'] == cat:
                result.append(j)
        heapsort(result, key2)
        print(f"\nЗатраты категории '{cat}':")
        for j in result:
            print(f"{j['date']} {j['person']} {j['summ']}")
    
    elif choose == '3':
        start_h = int(input("Начальный час: "))
        start_m = int(input("Начальная минута: "))
        end_h = int(input("Конечный час: "))
        end_m = int(input("Конечная минута: "))
        result = []
        for j in transactions:
            if j['direct'] == 'Расход':
                h, m = parse_time(j['time'])
                time_val = (h, m)
                if (start_h, start_m) <= time_val <= (end_h, end_m):
                    result.append(j)
        heapsort(result, key3)
        print(f"\nЗатраты с {start_h}:{start_m:02d} до {end_h}:{end_m:02d}:")
        for j in result:
            print(f"{j['summ']} {j['person']} {j['date']} {j['time']}")
    elif choose == '0':
        print("========ХОРОШЕГО ДНЯ!========")
        break




