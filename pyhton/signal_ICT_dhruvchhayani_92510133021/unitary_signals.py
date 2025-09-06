# unitary_signals.py

import numpy as np
import matplotlib.pyplot as plt

def unit_step(n):
    n = np.array(n)
    u = np.where(n >= 0, 1, 0)
    plt.stem(n, u)   # fixed
    plt.title("Unit Step Signal")
    plt.xlabel("n")
    plt.ylabel("u[n]")
    plt.grid(True)
    plt.show()
    return u

def unit_impulse(n):
    n = np.array(n)
    delta = np.where(n == 0, 1, 0)
    plt.stem(n, delta)   # fixed
    plt.title("Unit Impulse Signal")
    plt.xlabel("n")
    plt.ylabel("δ[n]")
    plt.grid(True)
    plt.show()
    return delta

def ramp_signal(n):
    n = np.array(n)
    r = np.where(n >= 0, n, 0)
    plt.stem(n, r)   # fixed
    plt.title("Ramp Signal")
    plt.xlabel("n")
    plt.ylabel("r[n]")
    plt.grid(True)
    plt.show()
    return r


if __name__ == "__main__":
    n = np.arange(-5, 6)
    print("Unit Step:", unit_step(n))
    print("Unit Impulse:", unit_impulse(n))
    print("Ramp Signal:", ramp_signal(n))
