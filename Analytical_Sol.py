import numpy as np
import matplotlib.pyplot as plt

# number of steps
n = 20
# number of time grids
nt = 10

# Length of object (m)
L = 0.2
# Density (kg/m^3)
rho = 1000.0
# Specific heat capacity (J/(kg*K))
c_p = 4186.0
# Thermal conductivity (W/(m*K))
k = 80.2
# thermal diffusivity (m^2/s)
alpha = k/(rho*c_p)
# Initial Temperature (K)
T_i = 373.15
# Surrounding Temperature (K)
T_inf = 293.15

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

def plot_solution(xi, Fo, theta_all):
    """
    Plots the analytical solution of the diffusion equation.
    
    Parameters:
    xi : np.ndarray
        Dimensionless positions at which the solution is evaluated.
    Fo : np.ndarray
        Dimensionless times at which the solution is evaluated.
    theta_all : np.ndarray
        The analytical solution evaluated at the specified positions and times.
    """
    plt.figure(figsize=(10, 6))
    for i in range(len(Fo)):
        plt.plot(xi, theta_all[i, :], label=f"Fo = {Fo[i]:.3f}")
    plt.xlabel('Dimensionless Position (xi)')
    plt.ylabel('Dimensionless Temperature (theta)')
    plt.title('Analytical Solution of Heat Equation')
    plt.legend()
    plt.grid()
    plt.show()


def T_analytical(theta_all, T_i, T_inf):
    """
    Returns the analytical temperature distribution based on the dimensionless temperature theta.
    """
    T = T_inf + (T_i - T_inf) * theta_all
    return T

def plot_T_distribution(x, t, T):
    plt.figure(figsize=(10,6))
    for i in range(len(t)):
        plt.plot(x, T[i, :], label=f"t = {t[i]:.3f}")
    plt.xlabel('Position (m)')
    plt.ylabel('Temperature (K)')
    plt.title('Analytical Temperature Distribution')
    plt.legend()
    plt.grid()
    plt.show()

def main():
    # parameters
    xi = np.linspace(0,1,n)
    Fo = np.linspace(0, 0.1, nt)
    #Fo = np.array([0.3]) # Single time step for testing

    # dimensional parameters
    x = xi * L
    t_c = L**2 / alpha
    t = Fo * t_c

    n_terms = 20
    theta_all = np.zeros((len(Fo), len(xi))) # rows = time, columns = position
    for i, f in enumerate(Fo):
        theta_all[i, :] = analytical_solution(xi, f, n_terms)
    if Fo[0] == 0:
        theta_all[0, :] = 1.0 # initial condition
        theta_all[0, 0] = 0.0 # boundary condition at xi=0
        theta_all[0, -1] = 0.0 # boundary condition at xi=1
    print (theta_all);
    plot_solution(xi, Fo, theta_all);
    T = T_analytical(theta_all, T_i, T_inf);
    print (T);
    plot_T_distribution(x, t, T);

if __name__ == "__main__":
    main()
