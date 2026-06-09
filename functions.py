def fill_time(what, maxborder, minborder):
    flag = True
    while flag:
        try:
            num = int(input(f"Введите {what}"))
            flag = False
        except ValueError:
            print("Нужно ввести число")
            flag = True
        if num > maxborder or num < minborder:
            print("Недопустимо")
            flag = True
    return num


def add_transaction(f1):
    day = fill_time("день ", 31,1) 
    month = fill_time("месяц ", 12,1) 
    year = fill_time("год ", 2100, 2000)
    data = str(day) + '.' + str(month) + '.' + str(year)
    f1.write(data + ' ')
    minutes = fill_time("минуты ", 60, 0) 
    hours = fill_time("час ", 24, 0) 
    time = str(hours) + ':' + str(minutes)
    f1.write(time + ' ')
    while True:
        prihod = int(input("Приход/расход?(Напишите 1 или 2) "))
        if prihod == 1:
            f1.write("Приход" + ' ')
            break
        elif prihod == 2:
            f1.write("Расход" + ' ')
            break
        else:
            print("Неверный ввод")
    category = input("Введите категорию ")
    f1.write(category + ' ')
    summ = fill_time("сумму ", 1000000, 1)
    f1.write(str(summ) + ' ')
    person = input("Ввдеите отправителя/получателя ")
    f1.write(person + '\n')
    print("ТРАНЗАКЦИЯ ЗАПОЛНЕНА")

def parse_date(date_str):
    day, month, year = date_str.split('.')
    return (int(year), int(month), int(day))

def parse_time(time_str):
    hours, minutes = time_str.split(':')
    return (int(hours), int(minutes))


def heapify(list_nums, heap_size, root, key_func):
    largest = root
    left = 2 * root + 1
    right = 2 * root + 2
    if left < heap_size and key_func(list_nums[left]) > key_func(list_nums[largest]):
        largest = left
    if right < heap_size and key_func(list_nums[right]) > key_func(list_nums[largest]):
        largest = right
    if largest != root:
        list_nums[root], list_nums[largest] = list_nums[largest], list_nums[root]
        heapify(list_nums, heap_size, largest, key_func)

def heapsort(list_nums, key_func):
    size = len(list_nums)
    for i in range(size // 2 - 1, -1, -1):
        heapify(list_nums, size, i, key_func)
    for i in range(size - 1, 0, -1):
        list_nums[i], list_nums[0] = list_nums[0], list_nums[i]
        heapify(list_nums, i, 0, key_func)


def key1(j):
    return (parse_date(j['date']), j['summ'])

def date_to_days(date):
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    year, month, day = date
    total = year * 365 + year // 4
    for m in range(1, month):
        total += days_in_month[m - 1]
        if m == 2 and (year % 4 == 0):
            total += 1
    total += day
    return total

def days_between(d1, d2):
    return date_to_days(d1) - date_to_days(d2)

def key2(j):
    d = parse_date(j['date'])
    return (-d[0], -d[1], -d[2], j['person'], -j['summ'])

def key3(j):
    return (-j['summ'], j['person'])
    