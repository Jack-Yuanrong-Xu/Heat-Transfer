import numpy as np
import matplotlib.pyplot as plt

# number of steps
n = 100
# number of time grids
nt = 100

# Length of object (m)
L = 1.0
# Density (kg/m^3)
rho = 1000.0
# Specific heat capacity (J/(kg*K))
c_p = 4186.0
# Thermal conductivity (W/(m*K))
k = 0.6

# parameters
xi = np.linspace(0,1,n)
Fo = np.linspace(0, 0.5, nt)
n_terms = 20

def analytical_solution(xi, Fo_n, n_terms):

    """
    Computes the analytical solution of the diffusion equation for a given position xi, time Fo, and diffusion coefficient D.
    
    Parameters:
    xi : float or np.ndarray
        Dimensionless position(s) at which to evaluate the solution.
    Fo_n : float
        Dimensionless time at which to evaluate the solution.
    n_terms : int
        Number of terms in the series solution.
        
    Returns:
    np.ndarray
        The analytical solution evaluated at the specified positions and time.
    """
    theta = np.zeros_like(xi, dtype=float)
    for k in range(1, n_terms + 1):   
        C_n = (1-(-1)**k)*2/(k*np.pi)
        theta_k = C_n * np.sin(k*np.pi*xi)*np.exp(-k**2*np.pi**2*Fo_n)
        theta += theta_k
    return theta

theta_all = np.zeros((len(Fo), len(xi))) # rows = time, columns = position
for i, f in enumerate(Fo):
    theta_all[i, :] = analytical_solution(xi, f, n_terms)

print (theta_all)
#def plot_solution():


