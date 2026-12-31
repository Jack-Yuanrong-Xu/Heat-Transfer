## Numerical Solution using Explicit method (FTCS)
import numpy as np
import matplotlib.pyplot as plt

n = 8
nt = 400

Fo_end = 0.4 # index of last time step Fo to compute

xi = np.linspace(0, 1, n+1)  # dimensionless position
Fo = np.linspace(0, Fo_end, nt+1)  # dimensionless time
r = Fo[1]/xi[1]**2 # stability criterion <= 0.5


def plot_theta_distribution(xi, Fo, theta):
    plt.figure(figsize=(10,6))
    plt.title('Numerical Solution of Heat Equation (FTCS)')
    for j in range(0, len(Fo), max(1, len(Fo)//10)):  # plot at most 5 time steps
        plt.plot(xi, theta[j,:], label=f"Fo = {Fo[j]:.3f}")
    plt.xlabel(r'Dimensionless Position ($\xi$)')
    plt.ylabel(r'Dimensionless Temperature ($\theta$)')
    plt.legend()
    plt.grid()
    plt.show()

def main():
    theta = np.zeros((nt+1, n+1)) # rows = time, columns = position
    theta[0,:] = 1 # IC
    theta[:,0] = 0 # BC 
    theta[:,-1] = 0 # BC

    for j in range(0, nt):
        for i in range(1, n):
            theta[j+1,i] = theta[j,i] + r*(theta[j,i+1] - 2*theta[j,i] + theta[j,i-1])

    print(f"r = {r:.4f}")
    #print(theta)
    plot_theta_distribution(xi, Fo, theta)
    

if __name__ == "__main__":
    main()