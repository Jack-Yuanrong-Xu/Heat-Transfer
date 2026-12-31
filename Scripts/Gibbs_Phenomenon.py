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

def Gibbs_analysis(n_term, xi, Fo):
    theta = np.zeros_like(xi, dtype=float) # rows = time, columns = position
    for k in range(1, n_term+1):
        C_n = (1-(-1)**k)*2/(k*np.pi)
        theta_k = C_n * np.sin(k*np.pi*xi)*np.exp(-k**2*np.pi**2*Fo)
        theta += theta_k


    return theta

def plot_solution(n_terms, xi, Fo, theta):
    fig, axes = plt.subplots(1, len(Fo), figsize=(15,4), sharey=True)
    for j, ax in enumerate(axes):
        for n, n_term in enumerate(n_terms):
            ax.plot(xi, theta[n, j, :], label=f"number of terms = {n_term}")
        ax.set_title(f"Fo = {Fo[j]:.3f}")
        ax.set_xlabel(r'Domensionless Position ($\xi$)')
        ax.grid()
    axes[0].set_ylabel(r'Dimensionless Temperature ($\theta$)')
    axes[0].legend()
    fig.suptitle("Gibbs Phenomenon")
    save_path = os.path.join(results_dir, "Gibbs_Phenomenon.png")
    fig.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.show()
    
def main():
    Fo_targets = [0, 0.05, 0.1]
    #Fo_targets = [0.00, 0.04, 0.08, 0.12, 0.16, 0.20]
    n_terms = [5, 50, 200]
    theta_all = np.zeros((len(n_terms), len(Fo_targets), len(xi_fine)))
    for n, n_term in enumerate(n_terms):
        for j, Fo_target in enumerate(Fo_targets):
            theta_all[n, j, :] = Gibbs_analysis(n_term, xi_fine, Fo_target)  

    plot_solution(n_terms, xi_fine, Fo_targets, theta_all)


if __name__ == "__main__":
    main()