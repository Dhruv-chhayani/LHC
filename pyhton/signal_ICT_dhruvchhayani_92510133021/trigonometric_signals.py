# trigonometric_signals.py

import numpy as np
import matplotlib.pyplot as plt

def sine_wave(A, f, phi, t):
    """
    Generates a sine wave.
    :param A: Amplitude
    :param f: Frequency (Hz)
    :param phi: Phase (radians)
    :param t: Time vector (numpy array)
    :return: NumPy array of sine wave values
    """
    y = A * np.sin(2 * np.pi * f * t + phi)
    plt.plot(t, y, label=f"Sine: A={A}, f={f}Hz, phi={phi} rad")
    plt.title("Sine Wave")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.legend()
    plt.show()
    return y


def cosine_wave(A, f, phi, t):
    """
    Generates a cosine wave.
    :param A: Amplitude
    :param f: Frequency (Hz)
    :param phi: Phase (radians)
    :param t: Time vector (numpy array)
    :return: NumPy array of cosine wave values
    """
    y = A * np.cos(2 * np.pi * f * t + phi)
    plt.plot(t, y, label=f"Cosine: A={A}, f={f}Hz, phi={phi} rad")
    plt.title("Cosine Wave")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.legend()
    plt.show()
    return y


def exponential_signal(A, a, t):
    """
    Generates an exponential signal.
    :param A: Amplitude
    :param a: Exponent coefficient
    :param t: Time vector (numpy array)
    :return: NumPy array of exponential values
    """
    y = A * np.exp(a * t)
    plt.plot(t, y, label=f"Exponential: A={A}, a={a}")
    plt.title("Exponential Signal")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.legend()
    plt.show()
    return y


# Example usage
if __name__ == "__main__":
    # Time vector from 0 to 1 sec, with 0.001 step
    t = np.arange(0, 1, 0.001)

    print("Sine Wave:", sine_wave(1, 5, 0, t))
    print("Cosine Wave:", cosine_wave(1, 5, 0, t))
    print("Exponential Signal:", exponential_signal(1, -5, t))
