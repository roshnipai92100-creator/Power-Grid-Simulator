# Imports
import matplotlib.pyplot as plt
import mplcursors
from utils import generate_ac_waveform

def plot_ac_waveform(peak_voltage: float | int, frequency: float | int, points: int) -> None:
    # Calculations
    times, voltages = generate_ac_waveform(peak_voltage, frequency, points)

    # Plotting
    plt.plot(times, voltages, color="blue", linewidth=2, label="Voltage")
    plt.legend()

    # Mouse hover (mplcursors)
    mplcursors.cursor(hover=True)

    # Labelling
    plt.xlabel("Time (s)")
    plt.ylabel("Voltage (V)")

    # Title
    plt.title(f"AC Voltage Waveform ({peak_voltage} V Peak, {frequency} Hz)")

    # Grid background
    plt.grid()

    # Displaying
    plt.show()

def main() -> None:
    # Values that are used for calculations
    peak_voltage = 10
    frequency = 50
    points = 100

    # Call plotting function
    plot_ac_waveform(peak_voltage, frequency, points)

if __name__ == "__main__":
    main()
