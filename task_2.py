#опять библиотеки
import numpy as np #массивы и матеша
import matplotlib.pyplot as plt #графики
from mpl_toolkits.mplot3d import Axes3D #3d графики 
#описание функции вар 7
#функция f(x1,x2)=−|sin(x_1)cos(x_2)exp(|1−(√(x_1^2+x_2^2)/π)|)|
def f(x1, x2):
    inner=np.abs(1-np.sqrt(x1**2+x2**2))/np.pi #вычисляю внутреннее выражение
    return np.abs(np.sin(x1)*np.cos(x2)*np.exp(inner)) #верн6улась к изнач. выражению
#параметры зададачи
x10=8.05502
x20=9.66459 #тестовая точка (условие)
y0=f(x10, x20) #значение в тест.точке
#интервалы по осям х1, х2 (условие)
x1_min=-10.0
x1_max=10.0
x2_min=-10.0
x2_max=10.0
#шаг дискретизации (чем меньше, тем глаже график)
step=0.05 #это 400 точек на заданном интервале
x1_vals=np.arange(x1_min, x1_max+step, step) #массив значений х1 на интервале от -10 до 10 с шагом 0.05
x2_vals=np.arange(x2_min, x2_max+step, step) #то же самое для х2
#терь создаю сетку где Х1 и Х2 это двумерные массивы (Х1 - все значения х1, Х2 аналогично)
X1,X2=np.meshgrid(x1_vals, x2_vals)
Y=f(X1,X2) #значение во всех точках сетки
#вывожу в консоль тест.точку и значение функции в ней
print("Тестовая точка:")
print("x1=", x10)
print("x2=", x20)
print("f(x1,x2)=", y0)
#делаю окно с 4 графиками (2 строки 2 столбца)
fig=plt.figure(figsize=(14, 10)) #размер окна 14х10 дюймов, fig - все окно, ах1 ах2 ах3 ах4 это области для графиков
    #1 график - 3д поверхность (изометрия)
ax1=fig.add_subplot(2, 2, 1, projection='3d') #область для 3д графика строка 1 стоблец 1
surf1=ax1.plot_surface(X1, X2, Y, cmap='viridis', edgecolor='none') #рисую поверх. Х1 Х2 сетка У значение фун. cmap цветовая схема(градиент)
#подписи осей
ax1.set_xlabel('x1')
ax1.set_ylabel('x2')
ax1.set_zlabel('y=f(x1,x2)')
ax1.set_title('1) 3D поверхность (изометрия)') #заголовок
ax1.scatter(x10, x20, y0, color='red', s=50, label=f'({x10}, {x20}, {y0:.3f})')
ax1.legend #эта вся лабуда для того чтобы тест.точку красным кружком отметить
fig.colorbar(surf1, ax=ax1, shrink=0.6, pad=0.1) #шкала показывает соответствие цвета и значения у
    #2 график - вид сверху
ax2=fig.add_subplot(2, 2, 2, projection='3d') #область для 3д графика строка 1 столбец 2
surf2=ax2.plot_surface(X1, X2, Y, cmap='viridis', edgecolor='none') #нарисовала ту же поверхность
ax2.view_init(elev=90, azim=-90) #вид сверху (угол наклона, поворот)
#подписи осей
ax2.set_xlabel('x1')
ax2.set_ylabel('x2')
ax2.set_zticks([]) #ось ZZZZZZZZ В МУСОР ее не надо
ax2.set_title('2) Вид сверху') #заголовок
fig.colorbar(surf2, ax=ax2, shrink=0.6, pad=0.1) #цветовая шкала
    #3 график - сечение при х2=х20
ax3=fig.add_subplot(2, 2, 3) #обычный 2д график строка 2 столбец 1
x1_plot=np.linspace(x1_min, x1_max, 500) #это массив значений х1 от -10 до 10 с мелким шагом чтобы типо линия плавная была
y1=f(x1_plot, x20) #значение функции при фиксированном х2=х20
ax3.plot(x1_plot, y1, 'b-', linewidth=2) #синяя линия толщиной 2
ax3.scatter(x10, y0, color='red', s=50, zorder=5) #опять точку в круг
#подписи осей
ax3.set_xlabel('x1')
ax3.set_ylabel(f'y=f(x1, {x20:.5f})')
ax3.set_title(f'3) Сечение при х2={x20:.5f}')
ax3.grid(True) #включаю сетку
    #4 график - сечение при х1=х10
ax4=fig.add_subplot(2, 2, 4) #2д график строка 2 столбец 2
x2_plot=np.linspace(x2_min, x2_max, 500) #такой же массив для х2
y2=f(x10, x2_plot) #значегние при х1=х10
ax4.plot(x2_plot, y2, 'g-', linewidth=2) #зелененькая линия
ax4.scatter(x20, y0, color='red', s=50, zorder=5) #точка круг точка круг аааа
#подписи осей
ax4.set_xlabel('x2')
ax4.set_ylabel(f'y=f({x10:.5f})')
ax4.set_title(f'4) Сечение при х2={x10:.5f}')
ax4.grid(True)
    #общий заголовок окна с тестовой точкой
plt.suptitle(f'Тестовая точка: ({x10}, {x20}), f={y0:.6f}', fontsize=12)
plt.tight_layout() #это автомотически подгоняет расположение графиков
plt.show() #а это показывает их на экране