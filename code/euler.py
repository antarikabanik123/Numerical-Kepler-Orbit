import numpy as np
import matplotlib.pyplot as plt
G=6.6743e-11
M_sun=1.989e30

def derivatives(state):
   x,y,vx,vy = state

   r=np.sqrt(x**2 + y**2)
   ax=-G*M_sun*x/r**3
   ay=-G*M_sun*y/r**3
   return np.array([vx,vy,ax,ay])
r0=1.496e11
x0=r0
y0=0
vx0=0
vy0=np.sqrt(G*M_sun/r0)

state0=np.array([x0,y0,vx0,vy0])
print(derivatives(state0))



def euler_step(state,dt):
    derivative = derivatives(state)
    newvalue = state + derivative*dt
    return newvalue
dt=86400 # 1day
state1 = euler_step(state0, dt)

print(state0)
print(state1)

dt = 86400
n_steps = 365

state = state0.copy()

trajectory = []

for i in range(n_steps):

    trajectory.append(state.copy())

    state = euler_step(state, dt)

trajectory = np.array(trajectory)

#Plot x and y

x = trajectory[:, 0]
y = trajectory[:, 1]


plt.figure(figsize=(7, 7))

plt.plot(x, y)

plt.scatter(0, 0, label="Sun")

plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Numerical Keplerian Orbit — Euler Method")
plt.axis("equal")
plt.legend()
plt.show()

#Energy

r = np.sqrt(x**2 + y**2)

vx = trajectory[:, 2]
vy = trajectory[:, 3]

energy = 0.5 * (vx**2 + vy**2) - G * M_sun / r

time_days = np.arange(n_steps)

plt.figure(figsize=(8, 5))

plt.plot(time_days, energy)

plt.xlabel("Time (days)")
plt.ylabel("Specific Energy (J/kg)")
plt.title("Energy Conservation — Euler Method")

plt.show()

#Energy error
initial_energy = energy[0]

energy_error = (energy - initial_energy) / abs(initial_energy) * 100

plt.figure(figsize=(8, 5))

plt.plot(time_days, energy_error)

plt.xlabel("Time (days)")
plt.ylabel("Energy Error (%)")
plt.title("Relative Energy Error — Euler Method")

plt.show()

# Angular Momentum 

Lz=x*vy - y*vx
initial_L = Lz[0]

L_error = (Lz - initial_L) / abs(initial_L) * 100

plt.figure(figsize=(8, 5))

plt.plot(time_days, L_error)

plt.xlabel("Time (days)")
plt.ylabel("Angular Momentum Error (%)")
plt.title("Angular Momentum Error — Euler Method")

plt.show()

print("Final Euler energy error =", energy_error[-1], "%")
print("Final Euler angular momentum error =", L_error[-1], "%")