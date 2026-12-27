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
