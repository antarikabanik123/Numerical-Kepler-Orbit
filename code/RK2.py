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

def rk2_step(state, dt):

    k1 = derivatives(state)

    state_mid = state + 0.5 * dt * k1

    k2 = derivatives(state_mid)

    new_state = state + dt * k2

    return new_state

dt = 86400

state1_rk2 = rk2_step(state0, dt)

print(state1_rk2)

dt = 86400
n_steps = 366

state = state0.copy()

trajectory_rk2 = []

for i in range(n_steps):

    trajectory_rk2.append(state.copy())

    state = rk2_step(state, dt)

trajectory_rk2 = np.array(trajectory_rk2)

#Plot x and y

x_rk2 = trajectory_rk2[:, 0]
y_rk2 = trajectory_rk2[:, 1]


plt.figure(figsize=(7, 7))

plt.plot(x_rk2, y_rk2)

plt.scatter(0, 0, label="Sun")

plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Numerical Keplerian Orbit — RK2 Method")
plt.axis("equal")
plt.legend()
plt.show()

#Energy

r_rk2 = np.sqrt(x_rk2**2 + y_rk2**2)

vx_rk2 = trajectory_rk2[:, 2]
vy_rk2 = trajectory_rk2[:, 3]

energy_rk2 = 0.5 * (vx_rk2**2 + vy_rk2**2) - G * M_sun / r_rk2

time_days = np.arange(n_steps)

plt.figure(figsize=(8, 5))

plt.plot(time_days, energy_rk2)

plt.xlabel("Time (days)")
plt.ylabel("Specific Energy (J/kg)")
plt.title("Energy Conservation — RK2 Method")

plt.show()

#Energy error
initial_energy_rk2 = energy_rk2[0]

energy_error_rk2 = (energy_rk2 - initial_energy_rk2) / abs(initial_energy_rk2) * 100

plt.figure(figsize=(8, 5))

plt.plot(time_days, energy_error_rk2)

plt.xlabel("Time (days)")
plt.ylabel("Energy Error (%)")
plt.title("Relative Energy Error — RK2 Method")

plt.show()

# Angular Momentum 

Lz_rk2=x_rk2*vy_rk2 - y_rk2*vx_rk2
initial_L_rk2 = Lz_rk2[0]

L_error_rk2 = (Lz_rk2 - initial_L_rk2) / abs(initial_L_rk2) * 100

plt.figure(figsize=(8, 5))

plt.plot(time_days, L_error_rk2)

plt.xlabel("Time (days)")
plt.ylabel("Angular Momentum Error (%)")
plt.title("Angular Momentum Error — RK2 Method")

plt.show()

print("Final RK2 energy error =", energy_error_rk2[-1], "%")
print("Final RK2 angular momentum error =", L_error_rk2[-1], "%")