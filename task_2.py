#опять библиотеки
import numpy as np #массивы и матеша
import matplotlib.pyplot as plt #графики
from mpl_toolkits.mplot3d import Axes3D #3d графики 
#описание функции вар 7
#функция f(x1,x2)=−|sin(x_1)cos(x_2)exp(|1−(√(x_1^2+x_2^2)/π)|)|
def f(x1, x2):
    inner=np.abs(1-np.sqrt(x1**2+x2**2))/np.pi #вычисляю внутреннее выражение
    return np.abs(np.sin(x1)*np.cos(x2)*np.exp(inner)) #верн6улась к изнач. выражению