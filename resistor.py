# Imports
import math

# Create Resistor class
class Resistor:
    """
    Represents individual resistors, usually inside a circuit

    Attributes:
        name (str): Name of the resistor
        resistance (float | int): Resistance of the resistor
        voltage (float | int | None): Voltage of the resistor (None if not calculated yet)
        current (float | int | None): Current of the resistor (None if not calculated yet)
        power (float | int | None): Power of the resistor (None if not calculated yet)
    """
    # Attribute creation
    def __init__(self, name: str, resistance: float | int) -> None:
        """
        Takes in name and resistance and creates a new resistor.

        Args:
            name (str): Name of the resistor
            resistance (float | int): Resistance of the resistor (must be positive)
        """
        # Checks
        if not isinstance(name, str):
            raise TypeError("\nResistor name must be a string")
        if len(name.strip()) == 0:
            raise ValueError("\nResistor name must contain at least one character")
        if type(resistance) not in (int, float):
            raise TypeError("\nResistance must be a number")
        if math.isinf(resistance):
            raise OverflowError("\nResistance cannot be infinity")
        if resistance <= 0 or math.isnan(resistance):
            raise ValueError("\nResistance must be a valid, positive number")


        self.name: str = name
        self.resistance: float | int = resistance
        self.voltage: float | int | None = None
        self.current: float | int | None = None
        self.power: float | int | None = None

    # Calculates the power of a resistor and stores results in voltage, current, and power attributes
    def calculate_power(self, voltage: float | int) -> float | int:
        """
        Calculates the power of individual resistors.

        Also calculates and reassigns the voltage, current, and power attributes.

        Args:
            voltage (float | int): Voltage of the resistor

        Returns:
            float | int: The power of the resistor in Watts (W)
        """
        # Check voltage input
        if type(voltage) not in (int, float):
            raise TypeError("\nVoltage must be a number")
        if math.isnan(voltage):
            raise ValueError("\nVoltage must be a valid number")
        if math.isinf(voltage):
            raise OverflowError("\nVoltage cannot be infinity")

        current: float | int = voltage / self.resistance

        # Check current calculation
        if math.isnan(current):
            raise ValueError("\nCurrent calculation is not a valid number, check voltage/resistance inputs")
        if math.isinf(current):
            raise OverflowError("\nCurrent calculation is infinity, check voltage/resistance inputs")

        power: float | int = voltage * current

        # Check power calculation
        if math.isnan(power):
            raise ValueError("\nPower calculation is not a valid number, check voltage/resistance inputs")
        if math.isinf(power):
            raise OverflowError("\nPower calculation is infinity, check voltage/resistance inputs")

        # Update attributes
        self.voltage: float | int = voltage
        self.current: float | int = current
        self.power: float | int = power
        return power

    def __str__(self) -> str:
        """
        Formats the resistor as a string

        Returns:
            str: A string representation of the resistor, including name and resistance of the resistor
        """
        return f"{self.name}: {self.resistance} Ω"

    def __setattr__(self, name: str, value: object) -> None:
        if name == "resistance" and hasattr(self, "resistance"):
            raise AttributeError("\nResistance cannot be changed after creation")
        elif name == "name" and hasattr(self, "name"):
            raise AttributeError("\nResistor names cannot be changed after creation")
        else:
            object.__setattr__(self, name, value)

    def __delattr__(self, name: str) -> None:
        if name == "resistance":
            raise AttributeError("\nResistance cannot be deleted")
        elif name == "name":
            raise AttributeError("\nResistor names cannot be deleted")
        else:
            object.__delattr__(self, name)
