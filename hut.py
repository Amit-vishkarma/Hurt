import numpy as np
import matplotlib.pyplot as plt
x=[2,2,6,6,2]
y=[2,6,6,2,2]

x1=[3,3,5,5]
y1=[2,4,4,2]

x2=[2,4,6]
y2=[6,9,6]

x3=[4,12,12,6]
y3=[9,9,6,6]

x4=[12,12,6]
y4=[6,2,2]

x5=[8,10]
y5=[9,6]

x6=[6,8]
y6=[9,6]

x7=[10,12]
y7=[9,6]

x8=[8,10,10,8,8]
y8=[5,5,3,3,5]

x9=[8,10]
y9=[4,4]

x10=[9,9]
y10=[5,3]

x11=[4]
y11=[7]


plt.plot(x,y ,color='c')
plt.plot(x1,y1 ,color='c')
plt.plot(x2,y2 ,color='c')
plt.plot(x3,y3 ,color='c')
plt.plot(x4,y4 ,color='c')
plt.plot(x5,y5 ,color='c')
plt.plot(x6,y6 ,color='c')
plt.plot(x7,y7 ,color='c')
plt.plot(x8,y8 ,color='c')
plt.plot(x9,y9 ,color='c')
plt.plot(x10,y10 ,color='c')
plt.scatter(x11,y11 ,color='c', s=1000)

plt.grid()
plt.title('Huts')
plt.show()
