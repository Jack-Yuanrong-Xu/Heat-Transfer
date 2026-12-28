## Euler (for Numerical Solution)

**Governing Equation**
```math
\frac{\partial\theta}{\partial\mathrm{Fo}} = \frac{\partial^2\theta}{\partial\mathrm{Fo}^2}
```
**Explicit forward-time, centered=space (FTCS) scheme**
Left-side (Time derivative) Approximation with forward Euler:
```math
\frac{\partial\theta}{\partial\mathrm{Fo}} = \lim_{\Delta\mathrm{Fo}\to\infty}\frac{\theta(\xi,\mathrm{Fo}+\Delta\mathrm{Fo})-\theta(\xi,\mathrm{Fo})}{\Delta\mathrm{Fo}}
```
```math
\frac{\partial\theta}{\partial\mathrm{Fo}} \approx \frac{\theta(\xi,\mathrm{Fo}+\Delta\mathrm{Fo})-\theta(\xi,\mathrm{Fo})}{\Delta\mathrm{Fo}}
```
Right-side (Space derivative) Approximation with cenr=tral difference:
In order to find the second derivative $\theta_{\xi\xi} (\frac{\partial^2\theta}{\partial\xi^2})$
```math
\frac{\partial\theta}{\partial\xi} \approx \frac{\theta(\xi+\Delta\xi,\mathrm{Fo})-\theta(\xi,\mathrm{Fo})}{\Delta\xi}
```
Apply this approximation to $\theta$ evaluated at both $\xi = \xi$, and $\xi = \xi + \Delta\xi$ with backward Euler:
```math
\theta_\xi(\xi,\mathrm{Fo}) \approx \frac{\theta(\xi,\mathrm{Fo})-\theta(\xi-\Delta\xi,\mathrm{Fo})}{\Delta\xi}
```
```math
\theta_\xi(\xi+\Delta\xi,\mathrm{Fo}) \approx \frac{\theta(\xi+\Delta\xi,\mathrm{Fo})-\theta(\xi,\mathrm{Fo})}{\Delta\xi}
```
Substituting into:
```math
\frac{\partial^2\theta}{\partial\xi^2} \approx \frac{\theta_\xi(\xi+\Delta\xi,\mathrm{Fo})-\theta_\xi(\xi,\mathrm{Fo})}{\Delta\xi}
```
We obtain the central difference for $\frac{\partial^2\theta}{\partial\xi^2}$:
```math
\frac{\partial^2\theta}{\partial\xi^2} \approx \frac{\theta_\xi(\xi+\Delta\xi,\mathrm{Fo}) - 2\theta(\xi,\mathrm{Fo})+\theta(\xi-\Delta\xi,\mathrm{Fo})}{\Delta\xi^2}
```
The dimensionless heat equation in discretized form is:
```math
\frac{\theta(\xi,\mathrm{Fo}+\Delta\mathrm{Fo})-\theta(\xi,\mathrm{Fo})}{\Delta\mathrm{Fo}} \approx \frac{\theta_\xi(\xi+\Delta\xi,\mathrm{Fo}) - 2\theta(\xi,\mathrm{Fo})+\theta(\xi-\Delta\xi,\mathrm{Fo})}{\Delta\xi^2}
```
The approximation for $\theta(\xi,\mathrm{Fo}+\Delta\mathrm{Fo})$ is:
```math
\theta(\xi,\mathrm{Fo}+\Delta\mathrm{Fo}) \approx \theta(\xi,\mathrm{Fo}) + \frac{\Delta\mathrm{Fo}}{\Delta\xi^2}(\theta_\xi(\xi+\Delta\xi,\mathrm{Fo}) - 2\theta(\xi,\mathrm{Fo})+\theta(\xi-\Delta\xi,\mathrm{Fo}))
```
Domain of the solution: $\xi \in (a,b)$.
Thus,
```math
\Delta\xi = \frac{b-a}{N}
```
where $a = 0, b = 1$ and $N$ = Number of steps,  
And,
```math
\Delta\mathrm{Fo} = \frac{\mathrm{Fo}_{end} - 0}{Nt},
```
where $\mathrm{Fo}_{end}$ is set end point and $Nt$ is the number of time steps.  
And the total number of position and time steps can be represented by a grid of points $(\xi_i, \mathrm{Fo}_j)$.  
For approximate values of $\theta(\xi,\mathrm{Fo})$ at specific $\xi$ & $\mathrm{Fo}$ values, the approximate solution can then be written as:
```math
\theta_{i,j+1} \approx \theta_{i,j} + r (\theta_{i+1,j}-2\theta_{i,j}+\theta_{i-1,j}).
```
where $r = \frac{\Delta\mathrm{Fo}}{\Delta\xi^2}$
The initial condition can be written as:
```math
\theta_{i,0} = 1,
```
and the fixed temperature boundary condition equations, which are Dirichlet BCs, can be written as:
```math
\theta_{0,j} = 0, \qquad \theta_{1,j} = 0.
```