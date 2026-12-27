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
\theta(\xi,\mathrm{Fo}) = \sum_{n=1,3,5,...}^{\infty}\frac{4}{n\pi}\sin(n\pi\xi)e^{-n^2\pi^2Fo}