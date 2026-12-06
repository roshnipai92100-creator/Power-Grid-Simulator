import math

# Function for calculating instantaneous voltage and current in AC circuits
def calculate_instantaneous_value(peak_value: float | int, frequency: float | int, time: float | int) -> float:
    # Input checks
    if peak_value <= 0 or not math.isfinite(peak_value):
        raise ValueError("\nPeak value must be a valid, positive number")
    if frequency <= 0 or not math.isfinite(frequency):
        raise ValueError("\nFrequency must be a valid, positive number")
    if time < 0 or not math.isfinite(time):
        raise ValueError("\nTime must be valid and either a positive number or 0")

    # Calculations
    instantaneous_value = peak_value * math.sin(2 * math.pi * frequency * time)
    return instantaneous_value

# Function for calculating voltage and current RMS (Root Mean Square)
def calculate_rms(peak_value: float | int) -> float:
    # Checks
    if peak_value < 0 or not math.isfinite(peak_value):
        raise ValueError("\nPeak value must be valid and either a positive number or 0")

    # Calculations
    rms = peak_value / math.sqrt(2)
    return rms

# Function for calculating the period (seconds/cycle)
def calculate_period(frequency: float | int) -> float:
    # Checks
    if frequency <= 0 or not math.isfinite(frequency):
        raise ValueError("\nFrequency must be a valid, positive number")

    period = 1 / frequency
    return period

# Function for generating a waveform
def generate_ac_waveform(peak_voltage: float | int, frequency: float | int, points: int) -> tuple[list[float], list[float]]:
    # Checks
    if peak_voltage <= 0 or not math.isfinite(peak_voltage):
        raise ValueError("\nPeak voltage must be valid, positive number")
    if frequency <= 0 or not math.isfinite(frequency):
        raise ValueError("\nFrequency must be a valid, positive number")
    if not isinstance(points, int) or isinstance(points, bool) or points <= 1:
        raise ValueError("\nPoints must be an integer and at least 2")

    # Empty list creation (will append to + return at end)
    times = []
    voltages = []

    # Calculate period and delta of time
    period = calculate_period(frequency)
    delta_time = period / (points - 1)

    # Calculations for each point
    for i in range(points):
        time = i * delta_time
        instantaneous_voltage = calculate_instantaneous_value(peak_voltage, frequency, time)

        times.append(time)
        voltages.append(instantaneous_voltage)

    # Return lists
    return times, voltages