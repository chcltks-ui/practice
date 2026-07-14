# подключение библиотек
import os # для папок
import math # для мат.функций
import matplotlib.pyplot as plt # для графиков
A=-0.25
x_min=-10.0
x_max=10.0
step=(x_max-x_min)/1000
if not os.path.exists("results")
os.makedirs("results")
x_vals[]
y_vals[]
with open("results/results.txt", "w", encoding='utf-8')
x=x_min
while x<=x_max+0.0001:
    sum1=0.0
    for i in range(1,6):
        sum1+=i*math.cos((i+1)*x+i)
        sum2=0.0
        for i in range(1,6):
            sum2+=i*math.cos((i+1)*A+1)
            y=sum1*sum2
