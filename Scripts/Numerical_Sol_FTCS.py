import numpy as np
import matplotlib.pyplot as plt

N = 20 # position intervals
r = 0.1 # (<= 0.5)
Fo_end = 0.4

dxi = 1/N
dFo = r * dxi**2
nt  = int(np.ceil(Fo_end / dFo))

def FTCS_num_sol(N, dFo, nt):

    xi = np.linspace(0, 1, N+1)
    # this generates N-1 steps, so rea spacing (dxi) becomes 1/(N-1), but r uses dxi = 1/N. 
    # Therefore, heat diffuses (N/(1-N)^2) (because dFo correlates to dxi^2), at N = 20, error is 11%
    Fo = np.arange(nt+1) * dFo
    dxi = xi[1] - xi[0]
    r = dFo / dxi**2

    theta = np.zeros((nt+1, N+1)) # rows = time, columns = position
    theta[0,:] = 1 # IC
    theta[:,0] = 0 # BC 
    theta[:,-1] = 0 # BC
    #comments: here, we have set IC and BC before the iterations.

    for j in range(0, nt):
        for i in range(1, N):
            theta[j+1,i] = theta[j,i] + r*(theta[j,i+1] - 2*theta[j,i] + theta[j,i-1])  

    return xi, Fo, theta

def plot_num_sol(xi, Fo, theta):

    plt.figure(figsize=(10,6))
    plt.title('Numerical Solution of Heat Equation (FTCS)')
    for j in range(0, len(Fo)):  
        plt.plot(xi, theta[j,:], label=f"Fo = {Fo[j]:.3f}")
    plt.xlabel(r'Dimensionless Position ($\xi$)')
    plt.ylabel(r'Dimensionless Temperature ($\theta$)')
    plt.legend()
    plt.grid()
    plt.show()

def main():

    xi, Fo, theta = FTCS_num_sol(N, dFo, nt)
    #print(Fo)
    Fo_targets = [0.00, 0.04, 0.08, 0.12, 0.16, 0.20]
    Fo_actual = np.zeros(len(Fo_targets))
    theta_num = np.zeros((len(Fo_targets),len(xi)))
    for i, Fo_target in enumerate(Fo_targets):
        j = round(Fo_target / dFo)
        Fo_actual[i]= Fo[j]
        theta_num[i,:] = theta[j,:]    
        #print(dFo, j, Fo[j])
        print(Fo[j], j)
    
    plot_num_sol(xi, Fo_actual, theta_num)

if __name__ == "__main__":
    main()
