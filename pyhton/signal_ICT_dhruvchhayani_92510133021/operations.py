# operations.py

import numpy as np
import matplotlib.pyplot as plt

def time_shift(signal, n, k):
    """
    Shifts the signal by k units.
    :param signal: Input signal values (numpy array)
    :param n: Time indices (numpy array)
    :param k: Shift amount (int), positive = right shift, negative = left shift
    :return: (shifted_signal, shifted_time)
    """
    shifted_n = n + k
    plt.stem(shifted_n, signal)
    plt.title(f"Time Shifted Signal (k={k})")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return signal, shifted_n


def time_scale(signal, n, k):
    """
    Scales the time axis of the signal by factor k.
    :param signal: Input signal values (numpy array)
    :param n: Time indices (numpy array)
    :param k: Scaling factor (int)
    :return: (scaled_signal, scaled_time)
    """
    scaled_n = n * k
    plt.stem(scaled_n, signal)
    plt.title(f"Time Scaled Signal (k={k})")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return signal, scaled_n


def signal_addition(signal1, signal2, n):
    """
    Adds two signals point-wise.
    :param signal1: First signal (numpy array)
    :param signal2: Second signal (numpy array)
    :param n: Time indices (numpy array)
    :return: Resultant signal
    """
    if len(signal1) != len(signal2):
        raise ValueError("Signals must have the same length")
    result = signal1 + signal2
    plt.stem(n, result)
    plt.title("Signal Addition")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return result


def signal_multiplication(signal1, signal2, n):
    """
    Multiplies two signals point-wise.
    :param signal1: First signal (numpy array)
    :param signal2: Second signal (numpy array)
    :param n: Time indices (numpy array)
    :return: Resultant signal
    """
    if len(signal1) != len(signal2):
        raise ValueError("Signals must have the same length")
    result = signal1 * signal2
    plt.stem(n, result)
    plt.title("Signal Multiplication")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return result


# Example usage
if __name__ == "__main__":
    n = np.arange(-5, 6)  # time indices
    x = np.where(n >= 0, 1, 0)  # unit step signal
    y = np.where(n == 0, 1, 0)  # impulse signal

    print("Time Shift:", time_shift(x, n, 2))
    print("Time Scale:", time_scale(x, n, 2))
    print("Addition:", signal_addition(x, y, n))
    print("Multiplication:", signal_multiplication(x, y, n))
