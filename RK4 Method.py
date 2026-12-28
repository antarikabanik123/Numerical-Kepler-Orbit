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

def rk4_step(state, dt):

    k1 = derivatives(state)

    k2 = derivatives(state + 0.5 * dt * k1)

    k3 = derivatives(state + 0.5 * dt * k2)

    k4 = derivatives(state + dt * k3)

    new_state = state + (dt / 6) * (k1 + 2*k2 + 2*k3 + k4)

    return new_state
dt = 86400

state1_rk4 = rk4_step(state0, dt)

print(state1_rk4)

dt = 86400
n_steps = 366

state = state0.copy()

trajectory_rk4 = []

for i in range(n_steps):

    trajectory_rk4.append(state.copy())

    state = rk4_step(state, dt)

trajectory_rk4 = np.array(trajectory_rk4)

#Plot x and y

x_rk4 = trajectory_rk4[:, 0]
y_rk4 = trajectory_rk4[:, 1]


plt.figure(figsize=(7, 7))

plt.plot(x_rk4, y_rk4)

plt.scatter(0, 0, label="Sun")

plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Numerical Keplerian Orbit — RK4 Method")
plt.axis("equal")
plt.legend()
plt.show()

#Energy

r_rk4 = np.sqrt(x_rk4**2 + y_rk4**2)

vx_rk4 = trajectory_rk4[:, 2]
vy_rk4 = trajectory_rk4[:, 3]

energy_rk4 = 0.5 * (vx_rk4**2 + vy_rk4**2) - G * M_sun / r_rk4

time_days = np.arange(n_steps)

plt.figure(figsize=(8, 5))

plt.plot(time_days, energy_rk4)

plt.xlabel("Time (days)")
plt.ylabel("Specific Energy (J/kg)")
plt.title("Energy Conservation — RK4 Method")

plt.show()

#Energy error
initial_energy_rk4 = energy_rk4[0]

energy_error_rk4 = (energy_rk4 - initial_energy_rk4) / abs(initial_energy_rk4) * 100

plt.figure(figsize=(8, 5))

plt.plot(time_days, energy_error_rk4)

plt.xlabel("Time (days)")
plt.ylabel("Energy Error (%)")
plt.title("Relative Energy Error — RK4 Method")

plt.show()

# Angular Momentum 

Lz_rk4=x_rk4*vy_rk4 - y_rk4*vx_rk4
initial_L_rk4 = Lz_rk4[0]

L_error_rk4 = (Lz_rk4 - initial_L_rk4) / abs(initial_L_rk4) * 100

plt.figure(figsize=(8, 5))

plt.plot(time_days, L_error_rk4)

plt.xlabel("Time (days)")
plt.ylabel("Angular Momentum Error (%)")
plt.title("Angular Momentum Error — RK4 Method")

plt.show()

print("Final RK4 energy error =", energy_error_rk4[-1], "%")
print("Final RK4 angular momentum error =", L_error_rk4[-1], "%")