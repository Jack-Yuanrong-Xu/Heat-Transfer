import numpy as np
import matplotlib.pyplot as plt
import os

# Get the directory wheere this Python file is located
project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Create a results directory inside the project
results_dir = os.path.join(project_dir, "results")
# Create the folder if it doesn't exist
os.makedirs(results_dir, exist_ok=True)


xi_fine = np.linspace(0, 1, 500)

def analytical_sol(xi, Fo, n_terms=100):
    theta = np.zeros_like(xi, dtype=float) # rows = time, columns = position
    for k in range(1, n_terms+1):
        C_n = (1-(-1)**k)*2/(k*np.pi)
        theta_k = C_n * np.sin(k*np.pi*xi)*np.exp(-k**2*np.pi**2*Fo)
        theta += theta_k

    print(Fo)

    return theta

def plot_solution(xi, Fo, theta):

    plt.figure(figsize=(10, 6))
    for j in range(len(Fo)):
        plt.plot(xi, theta[j, :], label=f"Fo = {Fo[j]:.3f}")
    plt.xlabel('Dimensionless Position (xi)')
    plt.ylabel('Dimensionless Temperature (theta)')
    plt.title('Analytical Solution of Heat Equation')
    plt.legend()
    plt.grid()
    save_path = os.path.join(results_dir, "Analytical_Sol.png")
    plt.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.show()
    
def main():
    Fo_targets = [0, 0.02, 0.05, 0.1, 0.2]
    #Fo_targets = [0.00, 0.04, 0.08, 0.12, 0.16, 0.20]
    theta_all = np.zeros((len(Fo_targets), len(xi_fine)))

    for j, Fo_target in enumerate(Fo_targets):
        theta_all[j, :] = analytical_sol(xi_fine, Fo_target)
        #if Fo_target == 0:
        #    theta_all[j, :] = 1.0 # IC
        #    theta_all[j, 0] = 0.0 # BC at xi=0
        #    theta_all[j, -1] = 0.0 # BC at xi=1   

    plot_solution(xi_fine, Fo_targets, theta_all)


if __name__ == "__main__":
    main()