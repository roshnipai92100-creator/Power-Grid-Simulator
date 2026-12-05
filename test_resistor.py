# Imports
from resistor import Resistor
import unittest

class TestResistorCreation(unittest.TestCase):
    # Test normal resistor creation
    def test_resistor_creation(self) -> None:
        resistor1: Resistor = Resistor("R1", 10)

        self.assertEqual(resistor1.name, "R1")
        self.assertAlmostEqual(resistor1.resistance, 10)

    # Test normal resistor creation: integer resistance
    def test_resistor_integer_resistance(self) -> None:
        resistor1: Resistor = Resistor("R1", 10)

        self.assertAlmostEqual(resistor1.resistance, 10)

    # Test normal resistor creation: float resistance
    def test_resistor_float_resistance(self) -> None:
        resistor1: Resistor = Resistor("R1", 10.5)

        self.assertAlmostEqual(resistor1.resistance, 10.5)

    # Test attribute values of voltage, current, and power
    def test_resistor_attributes(self) -> None:
        resistor1: Resistor = Resistor("R1", 10)

        # Check that initial values are None
        self.assertIsNone(resistor1.voltage)
        self.assertIsNone(resistor1.current)
        self.assertIsNone(resistor1.power)

        voltage: float | int = 12

        # Call calculate_power()
        resistor1.calculate_power(voltage)

        # Check values after call
        self.assertAlmostEqual(resistor1.voltage, 12)
        self.assertAlmostEqual(resistor1.current, 6/5)
        self.assertAlmostEqual(resistor1.power, 14.4)

        voltage: float | int = 24

        # Call calculate_power() again
        resistor1.calculate_power(voltage)

        # Check if attributes are updated every call
        self.assertAlmostEqual(resistor1.voltage, 24)
        self.assertAlmostEqual(resistor1.current, 12/5)
        self.assertAlmostEqual(resistor1.power, 57.6)

class TestResistorValidation(unittest.TestCase):
    # Test if TypeError is raised with invalid name type (non-strings)
    def test_resistor_invalid_name_type(self) -> None:
        with self.assertRaises(TypeError):
            Resistor(123, 10)
        with self.assertRaises(TypeError):
            Resistor(True, 10)
        with self.assertRaises(TypeError):
            Resistor(False, 10)
        with self.assertRaises(TypeError):
            Resistor(None, 10)
        with self.assertRaises(TypeError):
            Resistor([1, 2, 3], 10)

    # Test if ValueError is raised when name is empty/only whitespace
    def test_resistor_whitespace_name(self) -> None:
        with self.assertRaises(ValueError):
            Resistor("", 10)
        with self.assertRaises(ValueError):
            Resistor("  ", 10)

    # Test if TypeError is raised with invalid resistance type (non-float/ints)
    def test_resistor_invalid_resistance_type(self) -> None:
        with self.assertRaises(TypeError):
            Resistor("R1", "10")
        with self.assertRaises(TypeError):
            Resistor("R1", True)
        with self.assertRaises(TypeError):
            Resistor("R1", False)
        with self.assertRaises(TypeError):
            Resistor("R1", None)
        with self.assertRaises(TypeError):
            Resistor("R1", [1, 2, 3])

    # Test if ValueError is raised when resistance = 0
    def test_resistor_zero_resistance(self) -> None:
        with self.assertRaises(ValueError):
            Resistor("R1", 0)

    # Test if ValueError is raised when resistance is negative
    def test_resistor_negative_resistance(self) -> None:
        with self.assertRaises(ValueError):
            Resistor("R1", -10)

    # Test if ValueError is raised when resistance is NaN
    def test_resistor_invalid_resistance(self) -> None:
        with self.assertRaises(ValueError):
            Resistor("R1", float("nan"))

    # Test if OverflowError is raised when resistance is inf
    def test_resistor_infinite_resistance(self) -> None:
        with self.assertRaises(OverflowError):
            Resistor("R1", float("inf"))
        with self.assertRaises(OverflowError):
            Resistor("R1", float("-inf"))

class TestCalculatePower(unittest.TestCase):
    # Test normal power calculation (int values)
    def test_calculate_power_int_values(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)
        voltage: float | int = 12

        power: float | int = resistor1.calculate_power(voltage)

        self.assertAlmostEqual(power, 24)

    # Test normal power calculation (float values)
    def test_calculate_power_float_values(self) -> None:
        resistor1: Resistor = Resistor("R1", 5)
        voltage: float | int = 12.5

        power: float | int = resistor1.calculate_power(voltage)

        self.assertAlmostEqual(power, 31.25)

    # Test zero voltage calculations
    def test_calculate_power_zero_voltage(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)
        voltage: float | int = 0

        power: float | int = resistor1.calculate_power(voltage)

        self.assertAlmostEqual(power, 0)

    # Test negative voltage calculations
    def test_calculate_power_negative_voltage(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)
        voltage: float | int = -12

        power: float | int = resistor1.calculate_power(voltage)

        self.assertAlmostEqual(power, 24)

class TestCalculatePowerValidation(unittest.TestCase):
    # Test if TypeError is raised with invalid voltage type (non-float/ints)
    def test_calculate_power_invalid_voltage_type(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)

        with self.assertRaises(TypeError):
            resistor1.calculate_power("12")
        with self.assertRaises(TypeError):
            resistor1.calculate_power(True)
        with self.assertRaises(TypeError):
            resistor1.calculate_power(False)
        with self.assertRaises(TypeError):
            resistor1.calculate_power(None)
        with self.assertRaises(TypeError):
            resistor1.calculate_power([1, 2, 3])

    # Test if ValueError is raised when calculate_power is called when voltage is NaN
    def test_calculate_power_nan_voltage(self) -> None:
        resistor1: Resistor = Resistor("R1", 10)
        voltage1: float | int = float("nan")

        with self.assertRaises(ValueError):
            resistor1.calculate_power(voltage1)

    # Test if OverflowError is raised when calculate_power is called when voltage is inf
    def test_calculate_power_infinite_voltage(self) -> None:
        resistor1: Resistor = Resistor("R1", 10)

        voltage1: float | int = float("inf")
        voltage2: float | int = float("-inf")

        with self.assertRaises(OverflowError):
            resistor1.calculate_power(voltage1)
        with self.assertRaises(OverflowError):
            resistor1.calculate_power(voltage2)

class TestCalculatePowerOverflow(unittest.TestCase):
    # Test if OverflowError is raised when calculate_power is called
    def test_calculate_power_overflow_attributes(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)
        voltage1: float | int = 1e308

        with self.assertRaises(OverflowError):
            resistor1.calculate_power(voltage1)

        # Check that values were not updated
        self.assertIsNone(resistor1.voltage)
        self.assertIsNone(resistor1.current)
        self.assertIsNone(resistor1.power)

        voltage2: float | int = 12

        power: float | int = resistor1.calculate_power(voltage2)

        # Check that values were updated
        self.assertAlmostEqual(resistor1.voltage, 12)
        self.assertAlmostEqual(resistor1.current, 2)
        self.assertAlmostEqual(resistor1.power, 24)

        with self.assertRaises(OverflowError):
            resistor1.calculate_power(voltage1)

        # Check that values were not updated
        self.assertAlmostEqual(resistor1.voltage, 12)
        self.assertAlmostEqual(resistor1.current, 2)
        self.assertAlmostEqual(resistor1.power, 24)

class TestStringRepresentation(unittest.TestCase):
    # Test __str__ representation
    def test_string_representation(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)

        self.assertEqual(str(resistor1), "R1: 6 Ω")

class TestResistorImmutability(unittest.TestCase):
    # Test if AttributeError is raised when assigning to resistor.resistance
    def test_resistor_immutability_assigning_resistor_resistance(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)

        with self.assertRaises(AttributeError):
            resistor1.resistance = 3

    # Test if AttributeError is raised when assigning to resistor.name
    def test_resistor_immutability_assigning_resistor_name(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)

        with self.assertRaises(AttributeError):
            resistor1.name = "Resistor1"

    # Test if AttributeError is raised when deleting resistor.resistance
    def test_resistor_immutability_deleting_resistor_resistance(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)

        with self.assertRaises(AttributeError):
            del resistor1.resistance

    # Test if AttributeError is raised when deleting resistor.name
    def test_resistor_immutability_deleting_resistor_name(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)

        with self.assertRaises(AttributeError):
            del resistor1.name

    # Test if assigning to resistor.voltage works
    def test_resistor_immutability_assigning_calculated_attributes(self) -> None:
        resistor1: Resistor = Resistor("R1", 6)
        resistor1.calculate_power(12)

        # Test voltage, current, and power attributes after calculate_power
        self.assertAlmostEqual(resistor1.voltage, 12)
        self.assertAlmostEqual(resistor1.current, 2)
        self.assertAlmostEqual(resistor1.power, 24)

        # Assignment of voltage, current, and power
        resistor1.voltage = 6
        resistor1.current = 1
        resistor1.power = 6

        # Test voltage, current, and power attributes after assignment
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)
