from datetime import datetime # Библиотека со временем 

# Функция для вывода списка задач
def ToDoList(): 
    for i, task in enumerate(to_do_list, 1):
        print(f'{i}. {task}')

# Функция для добавление задачи
def AddTask(): 
    add_task = input('Введите задачу: ') # Вводит задачу
    to_do_list.append(add_task) # Добавляется в список
    
    print(f'\nВаша задача: {add_task}, успешно добавлена!') # Вывод об успешной операции

# Функция для удаление задачи
def DeleteTask():
    print('\nВаш список задач: ') # Список
    
    ToDoList() # Функция вывода списка
    
    choose_task_delete = int(input('\nВведите цифру задачи, которую нужно удалить: '))
    del to_do_list[choose_task_delete - 1] # Удаляем заданную задачу
                
    print('Вы успешно удалили вашу задачу!')

# Функция для изменение задачи
def ChangeTask():
    print('\nВаш список задач: ')
    
    ToDoList() # Функция вывода списка
    
    choose_task_insert = int(input('\nВведите цифру задачи, которую нужно изменить: '))
    insert_task_text = input('Введите задачу: ')
                
    to_do_list[choose_task_insert - 1] = insert_task_text # Меняем задачу на нужную задачу
                
    print(f'\nВаша задача отредактирована: {insert_task_text}')

# Словарь для названий дней недели на русском
DAYS = {
    0: 'Понедельник',
    1: 'Вторник',
    2: 'Среда',
    3: 'Четверг',
    4: 'Пятница',
    5: 'Суббота',
    6: 'Воскресенье'
}

to_do_list = [] # Список задач


# Цикл работы консоли
while True:
    now = datetime.now() # Берем время с ПК

    # Формируем дату и время
    date = now.strftime('%d.%m.%Y') # Выводим дату
    time = now.strftime('%H:%M') # Выводим время
    day = DAYS[now.weekday()] # Выводим день
    
    print('\n----------Planner----------') # Название консольного списка дел.
    print(f'Дата: {date}\nВремя: {time}\nДень недели: {day}') # Выводим результат.
    print(f'\nНа сегодня у вас {len(to_do_list)} дел.\n') # Выводим список задач в количестве
    
    ToDoList() # Функция вывода списка
                    
    print('---------------------------')
    print('\n1. Добавить\n2. Удалить\n3. Изменить\n4. Выйти') # Выбор действий
    
    choose_do = int(input('Выберите действие: ')) # Пользователь выбирает действие
    
    # Условия при выборе действий
    match choose_do: 
        case 1:
            AddTask() # Функция добавления задачи
        case 2:
            DeleteTask() # Функция удаление задачи
        case 3:
            ChangeTask() # Функция изменение задачи
        case 4:
            break
        case _:
            print('\nОшибка!Попробуйте заново')
    

