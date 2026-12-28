import numpy as np
import matplotlib.pyplot as plt

G = 6.6743e-11
M_sun = 1.989e30


def derivatives(state):
    x, y, vx, vy = state

    r = np.sqrt(x**2 + y**2)

    ax = -G * M_sun * x / r**3
    ay = -G * M_sun * y / r**3

    return np.array([vx, vy, ax, ay])
def rk4_step(state, dt):

    k1 = derivatives(state)

    k2 = derivatives(state + 0.5 * dt * k1)

    k3 = derivatives(state + 0.5 * dt * k2)

    k4 = derivatives(state + dt * k3)

    new_state = state + (dt / 6) * (k1 + 2*k2 + 2*k3 + k4)

    return new_state

r0 = 1.496e11

x0 = r0
y0 = 0

vx0 = 0
vy0 = np.sqrt(G * M_sun / r0)

state0 = np.array([x0, y0, vx0, vy0])

def simulate_orbit(dt, n_steps):

    state = state0.copy()

    trajectory = []

    for i in range(n_steps):

        trajectory.append(state.copy())

        state = rk4_step(state, dt)

    return np.array(trajectory)

def calculate_energy_error(trajectory):

    x = trajectory[:, 0]
    y = trajectory[:, 1]

    vx = trajectory[:, 2]
    vy = trajectory[:, 3]

    r = np.sqrt(x**2 + y**2)

    energy = 0.5 * (vx**2 + vy**2) - G * M_sun / r

    initial_energy = energy[0]

    energy_error = (
        (energy - initial_energy)
        / abs(initial_energy)
        * 100
    )

    return energy_error


dt_days = np.array([1.0, 0.5, 0.25, 0.125])

errors = []

for dt_day in dt_days:

    dt = dt_day * 86400

    n_steps = int(365 / dt_day)

    trajectory = simulate_orbit(dt, n_steps)

    energy_error = calculate_energy_error(trajectory)

    errors.append(abs(energy_error[-1]))

errors = np.array(errors)

print("Timestep (days):", dt_days)
print("Energy error (%):", errors)

plt.figure(figsize=(8, 5))

plt.loglog(dt_days, errors, "o-")

plt.xlabel("Timestep (days)")
plt.ylabel("Final Energy Error (%)")
plt.title("RK4 Convergence Study")

plt.grid(True)
plt.show()

orders = np.log(errors[:-1] / errors[1:]) / np.log(dt_days[:-1] / dt_days[1:])

print("Observed convergence orders:")
print(orders)

# TIME PERIOD

T_theory = 2 * np.pi * np.sqrt(r0**3 / (G * M_sun))

print("Theoretical orbital period =", T_theory, "seconds")
print("Theoretical orbital period =", T_theory / 86400, "days")
print("Theoretical orbital period =", T_theory / (365.25 * 86400), "years")