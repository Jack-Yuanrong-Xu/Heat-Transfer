import numpy as np
import matplotlib as plt

N = 30 # position intervals
r = 0.4 # (<= 0.5)
Fo_end = 0.4

dxi = 1/N
dFo = r * dxi**2
nt  = int(np.ceil(Fo_end / dFo))

def main():
    #print(len(nt))
    print(nt)
    f = np.arange(nt+1)
    print(len(f))
    print(f)
    print(dFo)
    Fo = np.arange(nt+1) * dFo



if __name__ == "__main__":
    main()
