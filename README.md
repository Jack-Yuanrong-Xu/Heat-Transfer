Heat Transfer Setup

## Purpose
Simulate 1-D Transient Heat Transfer using numerical methods and plot out the results

## Governing Equation
Starting from the general heat conduction equation with no internal generation:
```math
\nabla \cdot (k \nabla T) = \rho c_p \frac{\partial T}{\partial t}
```
Select the 1-D heat conduction type:
```math
k \frac{\partial^2 T}{\partial x^2} = \rho c_p \frac{\partial T}{\partial t}
```
With 
```math
\alpha = \frac{k}{\rho c_p}
```
the equation becomes:
```math
\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}
```

## Assumptions for a Plane Wall
- Constant properties, no internal generation, a wall thin in one direction
#depends if we want to set it this way

## Initial Conditions
- Uniform temperature
$T(x, 0) = T_i$
## Boundary Conditions
- Fixed temperature at both faces (Dirichlet)
$T(0,t) = T_s, \quad T(L,t) = T_s$

## Nondimensionalization

**Dimensionless Groups**\
We start by choosing dimentionless groups:
```math
\theta = \frac{T-T_\infty}{T_i - T_\infty}, \qquad \xi = \frac{x}{L_c}, \qquad \tau = \frac{t}{t_c}
```
Re-organizing them we obtain:
```math
T = \theta(T_i-T_\infty) + T_\infty, \qquad x = \xi L_c, \qquad t = \tau t_c
```

**Substitution** \
Substituting the dimentionless groups into the equation
```math
\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}
```
we can obtain
```math
\frac{T_i - T_\infty}{t_c} \frac{\partial \theta}{\partial \tau} = \alpha \frac{T_i - T_\infty}{L_c^2} \frac{\partial^2 \theta}{\partial \xi^2}
```
cancelling the term $(T_i-T_\infty)$ and regrouping we get:
```math
\frac{\partial \theta}{\partial \tau} = \frac{\alpha t_c}{L_c^2} \frac{\partial^2 \theta}{\partial \xi^2}
```

**Choice of  scale** \
Since the dimention is typically given, we choose the length scale
```math
L_c = L
```
and we choose the time scale to allow $\frac{\alpha t_c}{L^2} = 1$:
```math
t_c = \frac{L^2}{\alpha}
```

**Result**\
Notice that the dimentionless time variable $\tau$ actually equals to the Fourier's Number $\mathrm{Fo}$. 

```math
\tau = \frac{t}{t_c} = \frac{\alpha t}{L^2} = \mathrm{Fo}
```
Our dimnetionless equation becomes:
```math
\frac{\partial \theta}{\partial \mathrm{Fo}} = \frac{\partial^2 \theta}{\partial \xi^2}, \qquad \mathrm{Fo} = \frac{\alpha t}{L^2}

```

**Interpretation** \
Fo is the ratio of the time elapsed $t$ to the characteristic diffusion time across the wall, $t_c = L^2/\alpha$.

## Rewriting Initial and Boundary Conditions
We will rewrite the IC and BC's from $T(x,t)$ format to using the dimensionless variables $\theta(\xi,\mathrm{Fo})$ format.\
Recall that
```math
\theta = \frac{T-T_\infty}{T_i - T_\infty}, \qquad \xi = \frac{x}{L_c}, \qquad \tau = \frac{t}{t_c}
```

**IC:** 
```math
T(x,0) = T_i,
```
```math
t = 0,\qquad
\tau = 0,\qquad
```
```math
\theta = \frac{T_i-T_\infty}{T_i-T_\infty} = 1, 
```
We get:
```math
\theta (\xi, 0) = 1, \qquad 0 < \xi < 1
```
**BC:**\
Left face:
Since
```math
T(0,t) = T_\infty,
```
where
```math
x=0, \qquad \xi = 0.
```
Thus
```math
\theta = \frac{T_\infty-T_\infty}{T_i-T_\infty} = 0,
```
Thus
```math
\theta(0,Fo) = 0.
```

Right Face:
Since
```math
T(L,t) = T_\infty,
```
where
```math
x=L, \qquad \xi = 1.
```
Thus
```math
\theta = \frac{T_\infty-T_\infty}{T_i-T_\infty} = 0,
```
thus
```math
\theta(1,Fo) = 0.
```

## Separation of Variables (for Analytical Solution)
Let us set 
```math
\theta (\xi, \mathrm{Fo}) = X(\xi)\tau(\mathrm{Fo})
```
and
```math
\frac{\partial^2\theta}{\partial\xi^2} = \tau \frac{\mathrm{d}^2X}{\mathrm{d}\xi^2},
\qquad 
\frac{\partial\theta}{\partial\mathrm{Fo}} = X \frac{\mathrm{d}\tau}{\mathrm{d}\mathrm{Fo}}.

```
Substituting back in to the dimensionless heat equation, we have:
```math
\tau X"= X \tau',
```
regrouping, we get:
```math
\frac{X"}{X} = \frac{\tau'}{\tau}.
```
Since neither side of equaiton depends on eachothers' independent variables, we conclude they are constants and set:
```math
\frac{X"}{X} = -\lambda = \frac{\tau'}{\tau}

```
This results in:
```math
x"  = -\lambda X , \qquad and \qquad \tau' = - \lambda \tau.
```

The possible and common solution for $X(\xi)$ is to have:
```math
X(\xi)= e^{\sqrt{-\lambda}\xi}, \qquad and \qquad X" = -\lambda e^{\sqrt{-\lambda} \xi}.
```
And for $\tau(\mathrm{Fo})$, the possible solution is:
```math
\tau(\mathrm{Fo}) = e^{-\lambda\mathrm{Fo}}, \qquad and \qquad \tau' = -\lambda e^{-\lambda\mathrm{Fo}}
```

Based on Euler's Formula :
```math
e^{i\theta} = \cos\theta + \mathrm{i} \sin\theta,
```
where i is the imagineary number: $i^2=-1, \qquad i=\sqrt{-1} $,
we can set 
```math
\lambda = \mu^2
```
```math
\sqrt{-\lambda} = \sqrt{-\mu^2} = \pm\sqrt{-1}\mu
```
```math
\pm \sqrt{-\lambda} = \pm i \mu
```
Thus:
```math
X=e^{\pm i \mu \xi} = C_1 e^{i\mu\xi}+C_2 e^{-i\mu\xi}, and \quad \tau = Ce^{-\mu^2 \mathrm{Fo}}
```

Implementing Euler's formula:
```math
X = C_1(\cos(\mu\xi)+i \sin(\mu\xi)) + C_2(\cos(\mu\xi)-i\sin(\mu\xi)), 
```
becomes
```math
X = A\cos(\mu\xi)+ B\sin(\mu\xi)
```
Applying the boundary conditions:
```math
\theta(0,\mathrm{Fo}) = 0 \Rightarrow X(0)=0 \Rightarrow A(1)+B(0) = 0,
```
since $\quad \cos(0)=1 \quad and \quad \sin(0)=0$

Thus, 
```math
A = 0
```
And
```math
\theta(1, \mathrm{Fo})=0 \Rightarrow A\cos(\mu(1))+B\sin(\mu(1)) = 0,
```
```math
since \quad A = 0 \Rightarrow A\cos(\mu(1)) = 0,
```
Thus,

```math
B \sin(\mu) = 0,
```
To avoid trivial solution where $B=0$, we use eigenvalues and eigenfunctions:
```math
since \quad \sin(n\pi)=0, where \quad n = 1,2,3...,
```
then,
```math
\mu(1) = 0,
```
```math
\mu=\frac{n\pi}{1} \Rightarrow \mu = n\pi.
```
These result in the dimensionless equation at each node to be: 
```math
{\theta}_n(\xi,\mathrm{Fo})= X(\xi)\tau(\mathrm{Fo}) \Rightarrow {\theta}_n(\xi, \mathrm{Fo}) = B\sin(\mu\xi)\cdot Ce^{-\mu^2\mathrm{Fo}}.
```
```math
\theta_n(\xi,\mathrm{Fo}) = b_n \sin(n\pi\xi)\cdot e^{-(n\pi)^2\mathrm{Fo}}
```
And the equation using superposition is: 
```math
\theta(\xi,\mathrm{Fo}) = \sum_{n=1}^{\infty}C_n\sin(n\pi\xi)e^{-n^2\pi^2Fo}
```
Applying Initial Condition where $\mathrm{Fo}=0, \quad \theta(\xi,0)=1$, the resulting Fourier sine series of constant function "1" is:
```math
\theta(\xi,\mathrm{Fo}) = \sum_{n=1}^{\infty}C_n\sin(n\pi\xi)=1

```
Based on the Orthogonality of sine function:
```math
\int_{0}^{L}\sin(\frac{n\pi x}{L})\sin(\frac{m\pi x}{L})dx = \begin{cases} \frac{L}{2}, & if & n=m; \\ 0, & if & n\neq m. \end{cases}
```
We multiply each side of the equation by $\sin(\pi\xi)$ and then integrate from $0 \quad to \quad 1$ (note that L = 1 in this case):
```math
\int_{0}^{1}\sin(m\pi\xi)\cdot{1}=\int_{0}^{1}\sum_{n=1}^{\infty}C_n\sin(n\pi\xi)\cdot\sin(m\pi\xi)d\xi \Rightarrow \sum_{n=1}^{\infty}C_n\int_{0}^{1}\sin(n\pi\xi)\cdot\sin(m\pi\xi)d\xi
```
Based on the identity:

$\int\sin(cx)dx = -\frac{\cos(cx)}{c}$, where c is a constant,
```math
\frac{1-\cos(m\pi)}{m\pi} = \sum_{n=1}^{\infty}C_n\frac{1}{2}\delta _{mn},
```
where $\delta _{mn}$ is the Kronecker delta: 
```math
\delta_{mn} = \begin{cases} 1, & n=m; \\ 0, & n \neq m. \end{cases}
```
```math
\frac{1-\cos(m\pi)}{m\pi} = \frac{C_m}{2}
```
So,
```math
C_m = \frac{2(1-\cos(m\pi))}{m\pi} = \begin{cases} \frac{4}{m\pi}, & m (odd); \\ 0, & m (even) \end{cases}
```
Thus, combining IC $\theta = 1$ the equation becomes:
```math
\theta(\xi,\mathrm{Fo}) = \sum_{n=1,3,5,\dots}^{\infty}\frac{4}{n\pi}\sin(n\pi\xi)e^{-n^2\pi^2Fo}
```
## Bibliography
1. https://math.libretexts.org/Bookshelves/Differential_Equations/Differential_Equations_for_Engineers_%28Lebl%29/4%3A_Fourier_series_and_PDEs/4.06%3A_PDEs_separation_of_variables_and_the_heat_equation
2. https://www.math.toronto.edu/ivrii/PDE-textbook/Chapter4/S4.1.html
3. https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-fall-2006/d11b374a85c3fde55ec971fe587f8a50_heateqni.pdf
4. https://www.seu.ac.lk/jsc/publication/v5n1/paper1.pdf
5. https://tutorial.math.lamar.edu/Classes/DE/PeriodicOrthogonal.aspx
6. https://people.uncw.edu/hermanr/pde1/NumHeatEqn.pdf
