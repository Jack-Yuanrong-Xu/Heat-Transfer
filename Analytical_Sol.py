import numpy as np
import matplotlib.pyplot as plt

# number of steps
n = 100
# number of time grids
nt = 1000

# Length of object (m)
L = 1.0
# Density (kg/m^3)
rho = 1000.0
# Specific heat capacity (J/(kg*K))
c_p = 4186.0
# Thermal conductivity (W/(m*K))
k = 0.6


def dimensionless_variables(n, nt, L, rho, c_p, k):
    """
    Computes the dimensionless variables for the diffusion equation.
    
    Parameters:
    n : int
        Number of spatial steps.
    nt : int
        Number of time steps.
    L : float
        Length of the object (m).
    rho : float
        Density of the material (kg/m^3).
    c_p : float
        Specific heat capacity of the material (J/(kg*K)).
    k : float
        Thermal conductivity of the material (W/(m*K)).
        
    Returns:
    tuple
        A tuple containing the spatial grid, time grid, and diffusion coefficient.
    """
    # Spatial grid
    x = np.linspace(0, L, n)
    #xi = np.linspace(0, 1, n)
    #or
    xi = x / L  # Dimensionless spatial variable
    
    # Time grid
    Fo = np.linspace(0, 1, nt)  # Assuming a normalized time scale
    
    # Diffusion coefficient
    #D = k / (rho * c_p)
    
    return xi, Fo, D

def analytical_solution(xi, Fo, D):



    """
    Computes the analytical solution of the diffusion equation for a given position xi, time Fo, and diffusion coefficient D.
    
    Parameters:
    xi : float or np.ndarray
        Dimensionless position(s) at which to evaluate the solution.
    Fo : float
        Dimensionless time at which to evaluate the solution.
    D : float
        Diffusion coefficient.
        
    Returns:
    np.ndarray
        The analytical solution evaluated at the specified positions and time.
    """
    #return (1 / np.sqrt(4 * np.pi * D * Fo)) * np.exp(-xi**2 / (4 * D * Fo))