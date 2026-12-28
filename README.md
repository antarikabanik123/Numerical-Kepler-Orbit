# Numerical Keplerian Orbits

A computational study of Keplerian orbital motion using numerical integration methods.

## Overview

This project studies the numerical solution of a planetary orbit around a Sun-like star using three numerical integration methods:

- Euler method
- Second-order Runge–Kutta (RK2)
- Fourth-order Runge–Kutta (RK4)

The main objectives are to:

1. Simulate a circular Keplerian orbit.
2. Compare the accuracy of different numerical methods.
3. Test conservation of energy and angular momentum.
4. Study how the numerical error changes with timestep.
5. Investigate the convergence behavior of the RK4 method.

---

## Physical Model

The gravitational acceleration is given by

$$
\vec{a}=-\frac{GM}{r^3}\vec{r}
$$

where

$$
r=\sqrt{x^2+y^2}.
$$

The equations of motion are therefore

$$
\ddot{x}=-\frac{GMx}{r^3}
$$

$$
\ddot{y}=-\frac{GMy}{r^3}
$$

The simulation uses:

- Solar mass: $M_\odot = 1.989\times10^{30}\ \mathrm{kg}$
- Initial orbital radius: $r_0 = 1.496\times10^{11}\ \mathrm{m}$
- Gravitational constant: $G = 6.6743\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$

For the initial circular orbit,

$$
v_0=\sqrt{\frac{GM_\odot}{r_0}}
$$

giving

$$
v_0\approx2.98\times10^4\ \mathrm{m\,s^{-1}}
$$

or approximately

$$
v_0\approx29.8\ \mathrm{km\,s^{-1}}.
$$

---

## Numerical Methods

### Euler Method

The Euler method updates the state using

$$
\mathbf{y}_{n+1}
=
\mathbf{y}_n
+
\Delta t\,f(\mathbf{y}_n)
$$

It is simple and computationally inexpensive, but its accuracy is limited for long-term orbital integration.

### RK2

The second-order Runge–Kutta method used in this project evaluates the derivative at the beginning of the step and at an intermediate point.

The intermediate state is

$$
\mathbf{y}_{\mathrm{mid}}
=
\mathbf{y}_n
+
\frac{\Delta t}{2}
f(\mathbf{y}_n)
$$

The next state is then calculated as

$$
\mathbf{y}_{n+1}
=
\mathbf{y}_n
+
\Delta t\,f(\mathbf{y}_{\mathrm{mid}})
$$

### RK4

The fourth-order Runge–Kutta method evaluates the derivative at four points:

$$
k_1=f(\mathbf{y}_n)
$$

$$
k_2
=
f\left(
\mathbf{y}_n+\frac{\Delta t}{2}k_1
\right)
$$

$$
k_3
=
f\left(
\mathbf{y}_n+\frac{\Delta t}{2}k_2
\right)
$$

$$
k_4
=
f\left(
\mathbf{y}_n+\Delta t\,k_3
\right)
$$

The state is updated using

$$
\mathbf{y}_{n+1}
=
\mathbf{y}_n
+
\frac{\Delta t}{6}
\left(
k_1+2k_2+2k_3+k_4
\right)
$$

## Conservation Analysis

Two physical quantities were monitored during the simulation.

### Specific Energy

The specific orbital energy is

$$
\epsilon=
\frac{1}{2}(v_x^2+v_y^2)-\frac{GM}{r}
$$

The relative energy error was calculated using

$$
\text{Energy Error}
=
\frac{\epsilon-\epsilon_0}{|\epsilon_0|}
\times100
$$

### Angular Momentum

For planar motion,

$$
L_z=xv_y-yv_x
$$

The relative change in angular momentum was also used to assess numerical accuracy.

---

## Results

The final errors obtained for the one-year orbital simulation are:

| Method | Energy Error | Angular Momentum Error |
|---|---:|---:|
| Euler | 15.3021% | 8.6343% |
| RK2 | $3.9815\times10^{-4}\%$ | $1.9907\times10^{-4}\%$ |
| RK4 | $2.6293\times10^{-8}\%$ | $1.3146\times10^{-8}\%$ |

The results show a substantial improvement in accuracy when moving from Euler to RK2 and then to RK4.

The Euler method shows noticeable numerical drift, while RK2 and especially RK4 preserve the orbital quantities much more accurately.

---

## Timestep Convergence Study

A separate convergence study was performed using RK4 with timesteps of

$$
1,\quad0.5,\quad0.25,\quad0.125\ \mathrm{days}.
$$

The corresponding final energy errors were:

| Timestep (days) | Energy Error (%) |
|---:|---:|
| 1.000 | $2.62\times10^{-8}$ |
| 0.500 | $2.05\times10^{-11}$ |
| 0.250 | $2.52\times10^{-11}$ |
| 0.125 | $8.73\times10^{-13}$ |

The error decreases strongly as the timestep is reduced.

The measured convergence orders between successive timestep values were approximately

$$
4.998,\quad5.025,\quad4.851
$$

These values show high-order convergence consistent with the expected behavior of the RK4 method for this numerical experiment. At very small error levels, floating-point round-off can affect the measured convergence order.

---

## Figures

### Orbital Comparison

The simulated trajectories from Euler, RK2, and RK4 are compared to show the effect of numerical accuracy.

### Energy and Angular Momentum

Energy and angular momentum errors are monitored throughout the simulation to evaluate conservation properties.

### RK4 Convergence

The log-log convergence plot shows how the final energy error changes with timestep.

---

## Project Structure

```text
Numerical-Kepler-Orbit/
│
├── code/
│   ├── euler.py
│   ├── RK2.py
│   ├── RK4.py
│   └── convergence.py
│
├── figures/
│   ├── Angular momentum error/
│   ├── enegy error/
│   ├── Energy/
│   ├── orbits/
│   └── convergence.png
│
├── requirement.txt
├── results.txt
└── README.md
```

---

## Tools and Libraries

- Python
- NumPy
- Matplotlib
- Jupyter Notebook
- Visual Studio Code

Python dependencies are listed in `requirement.txt`.

---

## What I Learned

Through this project I gained practical experience with:

- Numerical solution of ordinary differential equations
- Newtonian orbital dynamics
- Euler and Runge–Kutta integration
- Energy and angular momentum conservation
- Numerical error analysis
- Timestep convergence
- Log-log analysis of numerical error
- Scientific visualization using Python
- Organizing computational physics work using GitHub

---

## Limitations

The current model is a simplified Newtonian two-body system.

It does not include:

- Planetary perturbations
- Relativistic effects
- Multi-body interactions
- Non-spherical gravitational fields
- Observational uncertainties

The primary purpose of the project is to study numerical integration and orbital dynamics.

---

## Future Work

Possible extensions include:

- Comparing the numerical and analytical orbital periods
- Simulating eccentric orbits
- Calculating orbital elements
- Studying long-term numerical stability
- Introducing perturbations
- Extending the simulation to multi-body systems
- Applying numerical orbit fitting to observational data

---

## Conclusion

This project demonstrates how the choice of numerical integration method affects the accuracy and stability of orbital simulations.

The comparison between Euler, RK2, and RK4 shows a clear improvement in conservation of energy and angular momentum with increasing numerical order. The timestep study further demonstrates the strong convergence of the RK4 integration scheme.

The project provides a foundation for more advanced computational studies involving orbital dynamics and astronomical data analysis.
