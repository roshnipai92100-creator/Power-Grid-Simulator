import math

# Get valid input function
def get_valid_number(prompt: str, positive_only: bool = False, int_only: bool = False) -> float | int:
    # Run until valid input
    while True:
        # Try to convert user input (str) to float
        try:
            number = float(input(prompt))
            # Check if number is finite
            if not math.isfinite(number):
                print("\nPlease enter a valid number")
                print("Try again\n")
                continue
            # Check if input is negative and is supposed to be positive
            elif positive_only and number <= 0:
                print("\nPlease enter a positive number")
                print("Try again\n")
                continue
            elif int_only and not number.is_integer():
                print("\nPlease enter an integer")
                print("Try again\n")
                continue

        # If conversion fails, warn user and run loop again
        except ValueError:
            print("\nPlease enter a valid number")
            print("Try again\n")
        # Break out of loop if input is valid
        else:
            return int(number) if int_only else number

# Function to check KVL law
def check_kvl(voltage: float | int, total_voltage_drop: float | int | None, tolerance: float = 1e-6) -> str:
    # Check if Kirchhoff's Voltage Law (KVL) is followed
    if total_voltage_drop is None:
        kvl_law = "N/A"
    else:
        voltage_error = voltage - total_voltage_drop
        if abs(voltage_error) <= tolerance:
            kvl_law = "PASSED"
        else:
            kvl_law = "FAILED"

    return kvl_law


# Function to check KCL law
def check_kcl(total_current: float | int, total_current_change: float | int | None, tolerance: float = 1e-6) -> str:
    # Check if Kirchhoff's Current Law (KCL) is followed
    if total_current_change is None:
        kcl_law = "N/A"
    else:
        current_error = total_current - total_current_change
        if abs(current_error) <= tolerance:
            kcl_law = "PASSED"
        else:
            kcl_law = "FAILED"

    return kcl_law

# Function to check power conservation
def check_power_conservation(total_power: float | int, source_power: float | int, tolerance: float = 1e-6) -> str:
    if abs(total_power - source_power) <= tolerance:
        power_conservation = "PASSED"
    else:
        power_conservation = "FAILED"

    return power_conservation
