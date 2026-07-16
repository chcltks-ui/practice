import sys #для работы с системой
import argparse #для разбора аргументов командной строки
import matplotlib.pyplot as plt
import os
#ща буду делать функцию для чтения данных из файла
def read_data(filename): 
    x_data=[] #список для х
    y_data=[] #список для у
    with open(filename, 'r', encoding='utf-8') as file: #открывваю файл для чтения
        for line in file: #чтоб читать построчно
            line=line.strip() #убирает лишние пробелы и переносы строк
            if not line:
                continue #скип пустых строк
            parts=line.split() #разделение строки по пробелам (х    у)
            if len(parts)==2: #добавление в списки если в строке ровно 2 числа
                try:
                    x_data.append(float(parts[0]))
                    y_data.append(float(parts[1]))
                except ValueError:
                    continue #скип строки если не преобразовывается в число
    return x_data, y_data 
#терь настройка парсинга аргументов командной строки
parser=argparse.ArgumentParser(description='Построение графика по данным из файла') #парсер с описанием программы
parser.add_argument('input_file', help='Имя входного файла (например, results.txt)') #обяз.аргумент - имя входного файла
parser.add_argument('--xticks', type=float, help='Шаг основных рисок по оси Х', default=None) #доп. параметр вар. 9
args=parser.parse_args() #разбираю аргументы командной строки 
if not os.path.exists(args.input_file): #проверка существования файла
    print(f"Ошибка: файл '{args.input_file}' не найден!")
    sys.exit(1) #завершаю прогу с ошибкой
x, y=read_data(args.input_file) #чтение данных из файла
if len(x)==0: #проверяю, что данные не пустые
    print(f"Ошибка: в файле '{args.input_file}' нет данных!")
    sys.exit(1)
print(f"Загружено {len(x)} точек из файла '{args.input_file}'")
#строю график
plt.figure(figsize=(10, 6)) #размер окна
plt.plot(x, y, color='blue', linewidth=2) #линия
#подписи
plt.xlabel('X')
plt.ylabel('F(X)')
plt.title('График функции (задание 3)')
plt.grid(True) #сетка
#если передан параметр --xticks - устанавливается шаг рисок по оси х
if args.xticks is not None:
    import numpy as np #импорт только если нужен тип чтоб просто так не тянулось
    x_min=min(x)
    x_max=max(x) #границы по иксу
    xtick_positions=np.arange(x_min, x_max+args.xticks, args.xticks) #массив для рисок от мин до макс с шагом args.xticks
    plt.xticks(xtick_positions) #установка рисок на ось х
    print(f"Шаг рисок по оси Х установлен: {args.xticks}")
plt.show() #показ графика