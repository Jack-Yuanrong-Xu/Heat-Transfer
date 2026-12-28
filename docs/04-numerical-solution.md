## Euler (for Numerical Solution)

**Governing Equation**\
```math
\frac{\partial\theta}{\partial\mathrm{Fo}} = \frac{\partial^2\theta}{\partial\mathrm{Fo}^2}
```
Left-side Approximation with forward Euler:
```math
\frac{\partial\theta}{\partial\mathrm{Fo}} = \lim_{\Delta\mathrm{Fo}\to\infty}\frac{\theta(\xi,\mathrm{Fo}+\Delta\mathrm{Fo})-\theta(\xi,\mathrm{Fo})}{\Delta\mathrm{Fo}}
```
```math
\frac{\partial\theta}{\partial\mathrm{Fo}} \approx \frac{\theta(\xi,\mathrm{Fo}+\Delta\mathrm{Fo})-\theta(\xi,\mathrm{Fo})}{\Delta\mathrm{Fo}}
```
Right-side Approximation:
In order to find the second derivative $\theta_\xi\xi (\frac{\partial^2\theta}{\partial\xi^2})$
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
\frac{\partial^2\theta}{\partial\xi^2}=\frac{\theta_\xi(\xi+\Delta\xi,\mathrm{Fo})-\theta_\xi(\xi,\mathrm{Fo})}{\Delta\xi}
```