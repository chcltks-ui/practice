# подключение библиотек
import os # для папок
import math # для мат.функций
import matplotlib.pyplot as plt # для графиков
# параметры функций (вар 16 задание 21)
A=-0.25
x_min=-10.0 # левая граница по х
x_max=10.0 # правая граница по х
step=(x_max-x_min)/1000 # щаг дискретизации 1000 точек
# если папки резы нет создать ее
if not os.path.exists("results"):
    os.makedirs("results")
# пустые списки для хранения точек
x_vals=[]
y_vals=[]
# открываем файл для записи
with open("results/results.txt", "w", encoding='utf-8') as file:
    x=x_min
    while x<=x_max+0.0001: # проходим по всем х от -10 до 10
    # первая сумма (зависит от х)
        sum1=0.0 #перезаписываем чтобы не было предыдущих значений
        for i in range(1,6):
            sum1+=i*math.cos((i+1)*x+i)
        # вторая сумма (не зависит)
        sum2=0.0
        for i in range(1,6):
            sum2+=i*math.cos((i+1)*A+i)
            #значение функции
        y=sum1*sum2
# записываю в файл х и у через 4 пробела
        file.write(str(x)+"    "+str(y)+"\n")
# сохраняю точки для графика
        x_vals.append(x)
        y_vals.append(y)
#перехожу к след х
        x+=step
print("Файл results.txt создан!")
# построение графика :(
plt.figure(figsize=(10, 6)) #размеры графика
plt.plot(x_vals, y_vals, color='blue', linewidth=2) #линия по точкам
#сетка и подписи
plt.grid(True)
plt.xlabel('X')
plt.ylabel('F(X')
plt.title('График функции для задания 1')
#сохраняю фото в папку
plt.savefig('results/graph_task_1.png')
#показываю график на экране
plt.show()
print("График сохранен в папку results как graph_task_1.png")
input("Нажмите Enter для выхода...") #это тип чтоб окно сразу не закрылось