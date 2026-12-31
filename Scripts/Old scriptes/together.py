import numpy as np
import matplotlib.pyplot as plt

# For analytial solution
n_a = 500
nt_a = 500

xi_a = np.linspace(0, 1, n_a)  # dimensionless position
Fo_a = np.linspace(0, 0.2, nt_a)  # dimensionless time

n_terms = 5

# For numerical solution
n = 10
nt = 100

xi = np.linspace(0, 1, n)  # dimensionless position
Fo = np.linspace(0, 0.2, nt)  # dimensionless time
r = Fo[1]/xi[1]**2 # stability criterion <= 0.5

def analytical_sol(xi_a, Fo_a, n_terms):
    theta_a = np.zeros((nt_a, n_a)) # rows = time, columns = position
    for j , f in enumerate(Fo_a):
        theta_a_j = np.zeros_like(xi_a)
        for k in range(1, n_terms+1):
            C_n = (1-(-1)**k)*2/(k*np.pi)
            theta_k = C_n * np.sin(k*np.pi*xi_a)*np.exp(-k**2*np.pi**2*f)
            theta_a_j += theta_k
        theta_a[j, :] = theta_a_j

    theta_a[0, :] = 1.0 # initial condition
    theta_a[0, 0] = 0.0 # boundary condition at xi=0
    theta_a[0, -1] = 0.0 # boundary condition at xi=1

    return theta_a

def numerical_sol(xi, Fo, r):
    theta_n = np.zeros((nt, n)) # rows = time, columns = position
        
    theta_n[0,:] = 1 # IC
    theta_n[:,0] = 0 # BC 
    theta_n[:,-1] = 0 # BC
    
    for j in range(0, nt-1):
        for i in range(1, n-1):
            theta_n[j+1,i] = theta_n[j,i] + r*(theta_n[j,i+1] - 2*theta_n[j,i] + theta_n[j,i-1])

    return theta_n

def plot_sol(theta_a, theta_n, Fo):
    plt.figure(figsize=(10,6))
    plt.title('Comparison of Analytical and Numerical Solutions')
    for j in range(0, len(Fo), max(1, len(Fo)//10)):  # plot at most 10 time steps
        plt.plot(xi_a, theta_a[j,:], label=f"Analytical Fo = {Fo[j]:.3f}")
        plt.plot(xi, theta_n[j,:], '--', label=f"Numerical Fo = {Fo[j]:.3f}")
    plt.xlabel(r'Dimensionless Position ($\xi$)')
    plt.ylabel(r'Dimensionless Temperature ($\theta$)')
    plt.legend()
    plt.grid()
    plt.show()


#def error_analysis():



def main():

    print(len(xi), len(Fo), f"{r:.2f}")
    if r > 0.5:
        print(f"Warning: Stability criterion not satisfied (r = {r:.2f} > 0.5). The numerical solution may be unstable.")

    theta_a = analytical_sol(xi_a, Fo_a, n_terms)

    theta_n = numerical_sol(xi, Fo, r)
    plot_sol(theta_a, theta_n, Fo)

if __name__ == "__main__":
    main()