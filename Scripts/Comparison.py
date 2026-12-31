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
xi_fine = np.linspace(0, 1, 500)  # fine grid for plotting

def plot_sol(xi_fine, theta_a, xi, theta_n, Fo_actual):
    plt.figure(figsize=(10,6))
    for i, Fo in enumerate(Fo_actual):
        plt.plot(xi_fine, theta_a[i,:], label=f"Analytical Fo = {Fo:.3f}")
        plt.plot(xi, theta_n[i,:], '--', label=f"Numerical Fo = {Fo:.3f}")
    plt.title('Comparison of Analytical and Numerical Solutions')
    plt.xlabel(r'Dimensionless Position ($\xi$)')
    plt.ylabel(r'Dimensionless Temperature ($\theta$)')
    plt.legend()
    plt.grid()
    save_path = os.path.join(results_dir, "Comparison.png")
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.show()


#def error_analysis():



def main():

    xi, Fo, theta_num = FTCS_num_sol(N, dFo, nt)

    #Fo_targets = [0.02, 0.05, 0.1, 0.2]
    Fo_targets = [0.001, 0.04, 0.08, 0.12, 0.16, 0.20]
    Fo_actual = []
    theta_a = np.zeros((len(Fo_targets), len(xi_fine)))
    theta_n = np.zeros((len(Fo_targets),len(xi)))
    for i, Fo_target in enumerate(Fo_targets):
        j = round(Fo_target / dFo)
        Fo_actual.append(Fo[j])
        theta_n[i,:] = theta_num[j,:] 
        theta_a[i,:] = analytical_sol(xi_fine, Fo[j])
        #print(Fo[j], j)
        #print(i)

    plot_sol(xi_fine, theta_a, xi, theta_n, Fo_actual)

    #troubleshoot

if __name__ == "__main__":
    main()

