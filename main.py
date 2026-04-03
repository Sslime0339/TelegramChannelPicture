
import numpy as np
import matplotlib.pyplot as plt


# =========================================================================
# 1 рисунок


linewidth = 10

dx = 0      # отступ графиков по x
povY = 0    # отступ камеры по y

x1 = np.linspace(-3.7, -1.1, 100)
y1 = np.sin(5*x1+1)+1

x2 = np.linspace(-np.sqrt(1/2), np.sqrt(1/2), 100)
y2 = -4*x2**2 + 2

x22 = np.linspace(-1/2, 1/2, 100)
y22 = 1 + x22*0

x3 = np.linspace(1.5-0.561, 1.5+0.561, 101)
y3 = 1.8*abs(x3-1.5)**(1/4) + 1.4*(x3-1.5)**2

fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111)


ax.plot(x1 + dx, y1, 'b', linewidth=linewidth, label="dwasd")
ax.plot(x2 + dx, y2, 'm', linewidth=linewidth, label="dwasd")
ax.plot(x22 + dx, y22, 'm', linewidth=linewidth)
ax.plot(x3 + dx, y3, 'r', linewidth=linewidth, label="dwasd")



ax.grid()
# ax.legend()
# ax.set_aspect('equal')

# по середине
ax.set_xlim(-4.5, 3)
ax.set_ylim(-2.75 + povY, 4.75 + povY)

plt.subplots_adjust(left=0, right=1, top=1, bottom=0, wspace=0.4, hspace=0.4)


fig.savefig("picture")
plt.show()




# ==================================================================================================
# 2 рисунок


linewidth = 10

dx = 0      # отступ графиков по x
povY = 0    # отступ камеры по y


fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111)


ax.plot(x1 + dx, y1, 'b', linewidth=linewidth, label="$\\sin(5x+1) + 1$")
ax.plot(x2 + dx, y2, 'm', linewidth=linewidth, label="$-4x^2 + 2$")
ax.plot(x22 + dx, y22, 'm', linewidth=linewidth)
ax.plot(x3 + dx, y3, 'r', linewidth=linewidth, label="$1.8 \\sqrt[4]{|x-1.5|} + 1.4 \\cdot (x-1.5)^2$")



ax.grid()
ax.legend()
# ax.set_aspect('equal')

# по середине
ax.set_xlim(-4.5, 3)
ax.set_ylim(-2.75 + povY, 4.75 + povY)

plt.subplots_adjust(left=0, right=1, top=1, bottom=0, wspace=0.4, hspace=0.4)


fig.savefig("picture2")
plt.show()
