Heat Transfer Setup

## Purpose
Simulate 1-D Transient Heat Transfer using numerical methods and plot out the results

## Theory
- [Governing equation and assumptions](docs/01-governnig-equation.md)
- [Nondimensionalization and the Fourier number](docs/02-nondimensionalization.md)
- [Analytical solution by separation of variables](docs/03-analytical-solution.md)
- [Numerical solution by discretization](docs/04-numerical-solution.md)

## Governing Equation
The 1-D governing heat equation is:
```math
\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}
```
With assumption of having constant temperature at each end of rod (same as that of the environment), and that the rod starts off at a uniform initial temperature. 

Initial condition and boundary conditions are:

The nondimensionalized heat equation and boundary conditions are:


The analytical solution to the nondimensionalized equation is:
```math
\theta(\xi,\mathrm{Fo}) = \sum_{n=1,3,5,...}^{\infty}\frac{4}{n\pi}\sin(n\pi\xi)e^{-n^2\pi^2Fo}
```
## Bibliography
1. https://math.libretexts.org/Bookshelves/Differential_Equations/Differential_Equations_for_Engineers_%28Lebl%29/4%3A_Fourier_series_and_PDEs/4.06%3A_PDEs_separation_of_variables_and_the_heat_equation
2. https://www.math.toronto.edu/ivrii/PDE-textbook/Chapter4/S4.1.html
3. https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-fall-2006/d11b374a85c3fde55ec971fe587f8a50_heateqni.pdf
4. https://www.seu.ac.lk/jsc/publication/v5n1/paper1.pdf
5. https://tutorial.math.lamar.edu/Classes/DE/PeriodicOrthogonal.aspx
6. https://people.uncw.edu/hermanr/pde1/NumHeatEqn.pdf
7. https://upcommons.upc.edu/server/api/core/bitstreams/0b80b5a8-de5f-4aec-8da6-ce31a8bc57af/content

