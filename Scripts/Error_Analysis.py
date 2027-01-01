import numpy as np
import matplotlib.pyplot as plt
from Analytical_Sol import analytical_sol
from Numerical_Sol_FTCS import FTCS_num_sol

import os

# Get the directory wheere this Python file is located
project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Create a results directory inside the project
results_dir = os.path.join(project_dir, "results")
# Create the folder if it doesn't exist
os.makedirs(results_dir, exist_ok=True)

N = 10 # position intervals
r = 0.1 # (<= 0.5)
Fo_end = 0.4

dxi = 1/N
dFo = r * dxi**2
nt  = int(np.ceil(Fo_end / dFo))

# For analytical solution
#xi_fine = np.linspace(0, 1, 500)  # fin6e grid for plotting

def error_analysis(N, theta_n, theta_a, Fo_actual):
    E_centre = np.zeros(len(Fo_actual))

    E_max = np.zeros(len(Fo_actual))

    for j in range(len(Fo_actual)):

        E_max[j] = np.max(np.abs(theta_n[j, :] - theta_a[j, :]))
        #E_max[j] = np.min(theta_n[j, :] - theta_a[j, :])
        E_centre[j] = theta_n[j, N//2] - theta_a[j, N//2]

    return E_centre, E_max
    

def plot_error(E_centre, E_max, Fo_actual):
    plt.figure(figsize=(10,6))
    plt.plot(Fo_actual, E_centre,'-', marker='o',label="Centre Err. ")
    plt.plot(Fo_actual, E_max, '--', marker='x', label="Max Err. ")
    plt.title('Centre Error and Max Error vs Fo @ Fixed Spatial steps')
    plt.xlabel(r'Dimensionless Time (Fo)')
    plt.ylabel(r'Error in  Dimensionless Temperature ($\theta$)')
    plt.legend()
    plt.grid()
    save_path = os.path.join(results_dir, "Error vs Fourier Number.png")
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.show()


def main():
    xi, Fo, theta_num = FTCS_num_sol(N, dFo, nt)

    #Fo_targets = [0.02, 0.05, 0.1, 0.2]
    Fo_targets = [0.001, 0.01, 0.02, 0.05, 0.08, 0.12, 0.16, 0.20]
    Fo_actual = []
    theta_a = np.zeros((len(Fo_targets), len(xi)))
    theta_n = np.zeros((len(Fo_targets),len(xi)))
    for i, Fo_target in enumerate(Fo_targets):
        j = round(Fo_target / dFo)
        Fo_actual.append(Fo[j])
        theta_n[i,:] = theta_num[j,:] 
        theta_a[i,:] = analytical_sol(xi, Fo[j])   

    E_centre, E_max = error_analysis(N, theta_n, theta_a, Fo_actual) 
    plot_error(E_centre, E_max, Fo_actual)


if __name__ == "__main__":
    main()