# Imports
from circuit import Circuit
from resistor import Resistor
import unittest

class TestCircuitCreation(unittest.TestCase):
    # Test valid circuit creation
    def test_circuit_creation_valid(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))

        self.assertEqual(circuit.name, "Main Circuit")
        self.assertEqual(circuit.components, ("series", resistor1, resistor2))

    # Test if TypeError is raised with invalid name type
    def test_circuit_creation_invalid_name_type(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        with self.assertRaises(TypeError):
            Circuit(123, ("series", resistor1, resistor2))

    # Test if ValueError is raised with empty name
    def test_circuit_creation_empty_name(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        with self.assertRaises(ValueError):
            Circuit("", ("series", resistor1, resistor2))

    # Test if ValueError is raised with whitespace-only name
    def test_circuit_creation_whitespace_name(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        with self.assertRaises(ValueError):
            Circuit("   ", ("series", resistor1, resistor2))

    # Test if TypeError is raised when components is not a tuple
    def test_circuit_creation_components_not_tuple(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        with self.assertRaises(TypeError):
            Circuit("Main Circuit", ["series", resistor1, resistor2])

    # Test if ValueError is raised when components is an empty tuple
    def test_circuit_creation_components_empty_tuple(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", tuple())

    # Test if ValueError is raised with an invalid connection type
    def test_circuit_creation_components_invalid_connection_type(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", ("mixed", resistor1, resistor2))

    # Test if ValueError is raised with a nested invalid connection type
    def test_circuit_creation_components_nested_invalid_connection_type(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 4)

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", ("series", resistor1, ("mixed", resistor2, resistor3)))

    # Test if ValueError is raised when only one component in components
    def test_circuit_creation_components_one_component(self) -> None:
        resistor1 = Resistor("R1", 6)

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", ("series", resistor1))

    # Test if ValueError is raised with duplicate resistor names
    def test_circuit_creation_components_duplicate_resistor_names(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R1", 3)

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", ("series", resistor1, resistor2))

    # Test if ValueError is raised with duplicate names in nested circuits
    def test_circuit_creation_components_duplicate_resistor_names_nested(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R2", 4)

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", ("series", resistor1,("parallel", resistor2, resistor3)))

    # Test if TypeError is raised when component is invalid type
    def test_circuit_creation_components_invalid_component_type(self) -> None:
        resistor1 = 6
        resistor2 = Resistor("R2", 3)

        with self.assertRaises(TypeError):
            Circuit("Main Circuit", ("series", resistor1, resistor2))

    # Test nested circuit creation of resistors different names
    def test_circuit_creation_nested_circuit(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        parallel = Circuit("Parallel", ("parallel", resistor1, resistor2))

        resistor3 = Resistor("R3", 4)

        main_circuit = Circuit("Main Circuit", ("series", parallel, resistor3))

        self.assertIsInstance(main_circuit, Circuit)

    # Test if ValueError is raised when resistors repeat names across Circuits
    def test_circuit_creation_duplicate_resistor_names_across_circuits(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        parallel = Circuit("Parallel", ("parallel", resistor1, resistor2))

        resistor3 = Resistor("R2", 4)

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", ("series", parallel, resistor3))

    # Test if ValueError is raised when a Circuit object contains 2 of the same Circuit objects
    def test_circuit_creation_same_circuit_twice(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        parallel = Circuit("Parallel", ("parallel", resistor1, resistor2))

        with self.assertRaises(ValueError):
            Circuit("Main Circuit", ("series", parallel, parallel))

class TestStringRepresentation(unittest.TestCase):
    # Test string representation with 2 resistors
    def test_string_representation_two_resistors(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))

        self.assertEqual(str(circuit), "Main Circuit: 2 resistors")

    # Test string representation with 3 resistors
    def test_string_representation_three_resistors(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 4)

        circuit = Circuit("Main Circuit", ("series", resistor1, resistor2, resistor3))

        self.assertEqual(str(circuit), "Main Circuit: 3 resistors")

    # Test string representation of deeply nested circuit
    def test_string_representation_deeply_nested_circuit(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 4)
        resistor4 = Resistor("R4", 5)
        resistor5 = Resistor("R5", 1)

        circuit = Circuit("Main Circuit", ("series", resistor1, ("parallel", resistor2, resistor3, ("parallel", resistor4, resistor5))))

        self.assertEqual(str(circuit), "Main Circuit: 5 resistors")

    # Test string representation of a Circuit object inside another Circuit object
    def test_string_representation_circuit_inside_circuit(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        parallel = Circuit("Parallel", ("parallel", resistor1, resistor2))

        resistor3 = Resistor("R3", 4)

        main_circuit = Circuit("Main Circuit", ("series", parallel, resistor3))

        self.assertEqual(str(main_circuit), "Main Circuit: 3 resistors")

class TestCountResistors(unittest.TestCase):
    # Test circuit with two resistors in series
    def test_count_resistors_two_resistors_series(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        components = ("series", resistor1, resistor2)

        circuit = Circuit("Main Circuit", components)

        self.assertEqual(circuit._count_resistors(components), 2)

    # Test circuit with two resistors in parallel
    def test_count_resistors_two_resistors_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        components = ("parallel", resistor1, resistor2)

        circuit = Circuit("Main Circuit", components)

        self.assertEqual(circuit._count_resistors(components), 2)

    # Test circuit with nested series-parallel circuit
    def test_count_resistors_nested_series_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 4)

        components = ("series", resistor1, ("parallel", resistor2, resistor3))

        circuit = Circuit("Main Circuit", components)

        self.assertEqual(circuit._count_resistors(components), 3)

    # Test deeply nested circuit
    def test_count_resistors_deeply_nested(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 4)
        resistor4 = Resistor("R4", 5)
        resistor5 = Resistor("R5", 1)

        components = ("series", resistor1, ("parallel", resistor2, resistor3, ("parallel", resistor4, resistor5)))

        circuit = Circuit("Main Circuit", components)

        self.assertEqual(circuit._count_resistors(components), 5)

class TestCalculateResistance(unittest.TestCase):
    # Test circuit with two resistors in series
    def test_calculate_resistance_two_resistors_series(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 4)

        circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))

        self.assertAlmostEqual(circuit.calculate_resistance(), 6)

    # Test circuit with three resistors in series
    def test_calculate_resistance_three_resistors_series(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 4)
        resistor3 = Resistor("R3", 6)

        circuit = Circuit("Main Circuit", ("series", resistor1, resistor2, resistor3))

        self.assertAlmostEqual(circuit.calculate_resistance(), 12)

    # Test circuit with two resistors in parallel
    def test_calculate_resistance_two_resistors_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))

        self.assertAlmostEqual(circuit.calculate_resistance(), 2)

    # Test circuit with three resistors in parallel
    def test_calculate_resistance_three_resistors_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 2)

        circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2, resistor3))

        self.assertAlmostEqual(circuit.calculate_resistance(), 1)

    # Test nested series-parallel circuit
    def test_calculate_resistance_nested_series_parallel(self) -> None:
        resistor1 = Resistor("R1", 10)
        resistor2 = Resistor("R2", 6)
        resistor3 = Resistor("R3", 3)

        circuit = Circuit("Main Circuit", ("series", resistor1, ("parallel", resistor2, resistor3)))

        self.assertAlmostEqual(circuit.calculate_resistance(), 12)

    # Test nested parallel-series circuit
    def test_calculate_resistance_nested_parallel_series(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 2)
        resistor3 = Resistor("R3", 4)

        circuit = Circuit("Main Circuit", ("parallel", resistor1, ("series", resistor2, resistor3)))

        self.assertAlmostEqual(circuit.calculate_resistance(), 3)

    # Test deeply nested circuit
    def test_calculate_resistance_deeply_nested_circuit(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 4)
        resistor4 = Resistor("R4", 5)
        resistor5 = Resistor("R5", 1)

        components = ("series", resistor1, ("parallel", resistor2, resistor3, ("series", resistor4, resistor5)))

        circuit = Circuit("Main Circuit", components)

        self.assertAlmostEqual(circuit.calculate_resistance(), 22/3)

    # Test resistance calculation of a Circuit object inside another Circuit object
    def test_calculate_resistance_circuit_inside_circuit(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        parallel = Circuit("Parallel", ("parallel", resistor1, resistor2))

        resistor3 = Resistor("R3", 4)

        main_circuit = Circuit("Main Circuit", ("series", parallel, resistor3))

        self.assertAlmostEqual(main_circuit.calculate_resistance(), 6)

    # Test resistance calculation of a Circuit object with 2 levels of nesting
    def test_calculate_resistance_circuit_double_nested(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        parallel = Circuit("Parallel", ("parallel", resistor1, resistor2))

        resistor3 = Resistor("R3", 4)

        series = Circuit("Series", ("series", parallel, resistor3))

        resistor4 = Resistor("R4", 5)

        main_circuit = Circuit("Main Circuit", ("series", series, resistor4))

        self.assertAlmostEqual(main_circuit.calculate_resistance(), 11)

    # Test resistance calculation of mixed Circuit objects and tuples
    def test_calculate_resistance_circuits_and_tuples(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        parallel = ("parallel", resistor1, resistor2)
        parallel_circuit = Circuit("Parallel Circuit", parallel)

        resistor3 = Resistor("R3", 4)
        resistor4 = Resistor("R4", 5)

        series = ("series", resistor3, resistor4)
        series_circuit = Circuit("Series Circuit", series)

        main_circuit = Circuit("Main Circuit", ("series", parallel_circuit, series_circuit))

        self.assertAlmostEqual(main_circuit.calculate_resistance(), 11)

class TestCircuitImmutability(unittest.TestCase):
    # Test if AttributeError is raised when assigning to circuit.components
    def test_circuit_immutability_assigning_circuit_components(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))

        with self.assertRaises(AttributeError):
            main_circuit.components = ("series", resistor1, resistor2)

    # Test if AttributeError is raised when assigning to circuit._components
    def test_circuit_immutability_assigning_circuit_private_components(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))

        with self.assertRaises(AttributeError):
            main_circuit._components = ("series", resistor1, resistor2)

    # Check if AttributeError is raised when assigning to circuit.name
    def test_circuit_immutability_assigning_circuit_name(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))

        with self.assertRaises(AttributeError):
            main_circuit.name = "Parallel Circuit"

    # Check if AttributeError is raised when trying to delete circuit.components
    def test_circuit_immutability_deleting_circuit_components(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))

        with self.assertRaises(AttributeError):
            del main_circuit.components

    # Check if AttributeError is raised when trying to delete circuit._components
    def test_circuit_immutability_deleting_circuit_private_components(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))

        with self.assertRaises(AttributeError):
            del main_circuit._components

    # Check if AttributeError is raised when trying to delete circuit.name
    def test_circuit_immutability_deleting_circuit_name(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))

        with self.assertRaises(AttributeError):
            del main_circuit.name

class TestCircuitCalculatePower(unittest.TestCase):
    # Test circuit with two resistors in series
    def test_calculate_power_two_resistors_series(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 4)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

    # Test circuit with two resistors in parallel
    def test_calculate_power_two_resistors_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 18)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 6)
        self.assertAlmostEqual(resistor2.current, 2)
        self.assertAlmostEqual(resistor2.power, 12)

    # Test circuit with three resistors in series
    def test_calculate_power_three_resistors_series(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2, resistor3))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 3)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 3)
        self.assertAlmostEqual(resistor1.current, 1/2)
        self.assertAlmostEqual(resistor1.power, 3/2)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3/2)
        self.assertAlmostEqual(resistor2.current, 1/2)
        self.assertAlmostEqual(resistor2.power, 3/4)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3/2)
        self.assertAlmostEqual(resistor3.current, 1/2)
        self.assertAlmostEqual(resistor3.power, 3/4)

    # Test circuit with three resistors in parallel
    def test_calculate_power_three_resistors_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2, resistor3))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 30)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 6)
        self.assertAlmostEqual(resistor2.current, 2)
        self.assertAlmostEqual(resistor2.power, 12)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 6)
        self.assertAlmostEqual(resistor3.current, 2)
        self.assertAlmostEqual(resistor3.power, 12)

    # Test nested series-parallel circuit
    def test_calculate_power_nested_series_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor3, ("parallel", resistor1, resistor2)))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 36/5)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 12/5)
        self.assertAlmostEqual(resistor1.current, 2/5)
        self.assertAlmostEqual(resistor1.power, 24/25)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 12/5)
        self.assertAlmostEqual(resistor2.current, 4/5)
        self.assertAlmostEqual(resistor2.power, 48/25)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 18/5)
        self.assertAlmostEqual(resistor3.current, 6/5)
        self.assertAlmostEqual(resistor3.power, 108/25)

    # Test nested parallel-series circuit
    def test_calculate_power_nested_parallel_series(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, ("series", resistor2, resistor3)))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 12)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3)
        self.assertAlmostEqual(resistor2.current, 1)
        self.assertAlmostEqual(resistor2.power, 3)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3)
        self.assertAlmostEqual(resistor3.current, 1)
        self.assertAlmostEqual(resistor3.power, 3)

    # Test triple-nested series-parallel-series circuit
    def test_calculate_power_triple_nested_series_parallel_series(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)
        resistor4 = Resistor("R4", 2)
        resistor5 = Resistor("R5", 4)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, ("parallel", resistor2, resistor3, ("series", resistor4, resistor5))))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 5)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 5)
        self.assertAlmostEqual(resistor1.current, 5/6)
        self.assertAlmostEqual(resistor1.power, 25/6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 1)
        self.assertAlmostEqual(resistor2.current, 1/3)
        self.assertAlmostEqual(resistor2.power, 1/3)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 1)
        self.assertAlmostEqual(resistor3.current, 1/3)
        self.assertAlmostEqual(resistor3.power, 1/3)

        # Check if resistor4's attributes were updated
        self.assertAlmostEqual(resistor4.voltage, 1/3)
        self.assertAlmostEqual(resistor4.current, 1/6)
        self.assertAlmostEqual(resistor4.power, 1/18)

        # Check if resistor5's attributes were updated
        self.assertAlmostEqual(resistor5.voltage, 2/3)
        self.assertAlmostEqual(resistor5.current, 1/6)
        self.assertAlmostEqual(resistor5.power, 1/9)

    # Test triple-nested parallel-series-parallel circuit
    def test_calculate_power_triple_nested_parallel_series_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)
        resistor4 = Resistor("R4", 2)
        resistor5 = Resistor("R5", 4)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor4, ("series", resistor2, resistor5, ("parallel", resistor1, resistor3))))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 22)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 4/3)
        self.assertAlmostEqual(resistor1.current, 2/9)
        self.assertAlmostEqual(resistor1.power, 8/27)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 4/3)
        self.assertAlmostEqual(resistor3.current, 4/9)
        self.assertAlmostEqual(resistor3.power, 16/27)

        # Check if resistor4's attributes were updated
        self.assertAlmostEqual(resistor4.voltage, 6)
        self.assertAlmostEqual(resistor4.current, 3)
        self.assertAlmostEqual(resistor4.power, 18)

        # Check if resistor5's attributes were updated
        self.assertAlmostEqual(resistor5.voltage, 8/3)
        self.assertAlmostEqual(resistor5.current, 2/3)
        self.assertAlmostEqual(resistor5.power, 16/9)

    # Test series circuit containing a parallel circuit object
    def test_calculate_power_series_circuit_containing_parallel_circuit(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        parallel_circuit = Circuit("Parallel Circuit", ("parallel", resistor1, resistor2))
        main_circuit = Circuit("Main Circuit", ("series", resistor3, parallel_circuit))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 72/10)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 12/5)
        self.assertAlmostEqual(resistor1.current, 2/5)
        self.assertAlmostEqual(resistor1.power, 24/25)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 12/5)
        self.assertAlmostEqual(resistor2.current, 4/5)
        self.assertAlmostEqual(resistor2.power, 48/25)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 18/5)
        self.assertAlmostEqual(resistor3.current, 6/5)
        self.assertAlmostEqual(resistor3.power, 108/25)

    # Test parallel circuit containing a series circuit
    def test_calculate_power_parallel_circuit_containing_series_circuit(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        series_circuit = Circuit("Series Circuit", ("series", resistor2, resistor3))
        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, series_circuit))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 12)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3)
        self.assertAlmostEqual(resistor2.current, 1)
        self.assertAlmostEqual(resistor2.power, 3)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3)
        self.assertAlmostEqual(resistor3.current, 1)
        self.assertAlmostEqual(resistor3.power, 3)

    # Test multi-nested circuit objects
    def test_calculate_power_multi_nested_circuit_objects(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)
        resistor4 = Resistor("R5", 4)
        resistor5 = Resistor("R6", 4)
        resistor6 = Resistor("R7", 2)

        parallel_circuit = Circuit("Parallel Circuit", ("parallel", resistor1, resistor2))
        series_circuit = Circuit("Series Circuit", ("series", resistor5, resistor6))
        main_circuit = Circuit("Main Circuit", ("series", resistor4, ("series", parallel_circuit, ("series", series_circuit, resistor3))))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 12/5)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 4/5)
        self.assertAlmostEqual(resistor1.current, 2/15)
        self.assertAlmostEqual(resistor1.power, 8/75)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 4/5)
        self.assertAlmostEqual(resistor2.current, 4/15)
        self.assertAlmostEqual(resistor2.power, 16/75)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 6/5)
        self.assertAlmostEqual(resistor3.current, 2/5)
        self.assertAlmostEqual(resistor3.power, 12/25)

        # Check if resistor4's attributes were updated
        self.assertAlmostEqual(resistor4.voltage, 8/5)
        self.assertAlmostEqual(resistor4.current, 2/5)
        self.assertAlmostEqual(resistor4.power, 16/25)

        # Check if resistor5's attributes were updated
        self.assertAlmostEqual(resistor5.voltage, 8/5)
        self.assertAlmostEqual(resistor5.current, 2/5)
        self.assertAlmostEqual(resistor5.power, 16/25)

        # Check if resistor6's attributes were updated
        self.assertAlmostEqual(resistor6.voltage, 4/5)
        self.assertAlmostEqual(resistor6.current, 2/5)
        self.assertAlmostEqual(resistor6.power, 8/25)

    # Test a mix of circuit objects and tuples
    def test_calculate_power_circuit_objects_and_tuples(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)
        resistor4 = Resistor("R5", 4)
        resistor5 = Resistor("R6", 4)

        series_circuit = Circuit("Series Circuit", ("series", resistor2, resistor3))
        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, series_circuit, ("series", resistor4, resistor5)))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 33/2)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3)
        self.assertAlmostEqual(resistor2.current, 1)
        self.assertAlmostEqual(resistor2.power, 3)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3)
        self.assertAlmostEqual(resistor3.current, 1)
        self.assertAlmostEqual(resistor3.power, 3)

        # Check if resistor4's attributes were updated
        self.assertAlmostEqual(resistor4.voltage, 3)
        self.assertAlmostEqual(resistor4.current, 3/4)
        self.assertAlmostEqual(resistor4.power, 9/4)

        # Check if resistor5's attributes were updated
        self.assertAlmostEqual(resistor5.voltage, 3)
        self.assertAlmostEqual(resistor5.current, 3/4)
        self.assertAlmostEqual(resistor5.power, 9/4)

    # Test circuit with zero voltage
    def test_calculate_power_zero_voltage(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage = 0

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 0)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 0)
        self.assertAlmostEqual(resistor1.current, 0)
        self.assertAlmostEqual(resistor1.power, 0)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 0)
        self.assertAlmostEqual(resistor2.current, 0)
        self.assertAlmostEqual(resistor2.power, 0)

    # Test circuit with negative voltage
    def test_calculate_power_negative_voltage(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage = -6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 4)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, -4)
        self.assertAlmostEqual(resistor1.current, -2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, -2)
        self.assertAlmostEqual(resistor2.current, -2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

    # Test circuit with floating-point-voltage
    def test_calculate_power_float_voltage(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage = 6.5

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 169/36)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 13/3)
        self.assertAlmostEqual(resistor1.current, 13/18)
        self.assertAlmostEqual(resistor1.power, 169/54)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 13/6)
        self.assertAlmostEqual(resistor2.current, 13/18)
        self.assertAlmostEqual(resistor2.power, 169/108)

    # Test if TypeError is raised with invalid voltage type (non-float/ints)
    def test_calculate_power_invalid_voltage_type(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))

        with self.assertRaises(TypeError):
            main_circuit.calculate_power("12")
        with self.assertRaises(TypeError):
            main_circuit.calculate_power(True)
        with self.assertRaises(TypeError):
            main_circuit.calculate_power(False)
        with self.assertRaises(TypeError):
            main_circuit.calculate_power(None)
        with self.assertRaises(TypeError):
            main_circuit.calculate_power([1, 2, 3])
        with self.assertRaises(TypeError):
            main_circuit.calculate_power((12,))

    # Test if ValueError is raised when calculate_power is called when voltage is NaN
    def test_calculate_power_nan_voltage(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage1 = float("nan")

        with self.assertRaises(ValueError):
            main_circuit.calculate_power(voltage1)

    # Test if OverflowError is raised when calculate_power is called when voltage is inf
    def test_calculate_power_infinite_voltage(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage1 = float("inf")
        voltage2 = float("-inf")

        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage1)
        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage2)

    # Test if resistor attributes update every call
    def test_calculate_power_resistor_attributes_update_every_call(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage1 = 6
        voltage2 = 3

        # Check total power (1)
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 4)

        # Check if resistor1's attributes were updated (1)
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated (1)
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

        # Check total power (2)
        self.assertAlmostEqual(main_circuit.calculate_power(voltage2), 1)

        # Check if resistor1's attributes were updated (2)
        self.assertAlmostEqual(resistor1.voltage, 2)
        self.assertAlmostEqual(resistor1.current, 1/3)
        self.assertAlmostEqual(resistor1.power, 2/3)

        # Check if resistor2's attributes were updated (2)
        self.assertAlmostEqual(resistor2.voltage, 1)
        self.assertAlmostEqual(resistor2.current, 1/3)
        self.assertAlmostEqual(resistor2.power, 1/3)

    # Test if calling calculate_power() on one circuit doesn't change unrelated resistor attributes
    def test_calculate_power_unrelated_resistor_attributes_dont_update(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)
        resistor4 = Resistor("R4", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 4)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

        # Check if resistor3's attributes were NOT updated
        self.assertIsNone(resistor3.voltage)
        self.assertIsNone(resistor3.current)
        self.assertIsNone(resistor3.power)

        # Check if resistor4's attributes were NOT updated
        self.assertIsNone(resistor4.voltage)
        self.assertIsNone(resistor4.current)
        self.assertIsNone(resistor4.power)

    # Test if calling calculate_power() with zero voltage updates resistor attributes
    def test_calculate_power_zero_voltage_updates_attributes(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage1 = 6
        voltage2 = 0

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 4)

        # Check if resistor1's attributes updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage2), 0)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 0)
        self.assertAlmostEqual(resistor1.current, 0)
        self.assertAlmostEqual(resistor1.power, 0)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 0)
        self.assertAlmostEqual(resistor2.current, 0)
        self.assertAlmostEqual(resistor2.power, 0)

    # Test if OverflowError is raised when voltage is very big
    def test_calculate_power_very_large_voltage(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage = 1e308

        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage)

        # Check if resistor1's attributes were NOT updated
        self.assertIsNone(resistor1.voltage)
        self.assertIsNone(resistor1.current)
        self.assertIsNone(resistor1.power)

        # Check if resistor2's attributes were NOT updated
        self.assertIsNone(resistor2.voltage)
        self.assertIsNone(resistor2.current)
        self.assertIsNone(resistor2.power)

    # Test if resistors keep their attributes after a ValueError
    def test_calculate_power_resistor_attributes_after_error(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage1 = 6
        voltage2 = float("nan")

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 4)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

        with self.assertRaises(ValueError):
            main_circuit.calculate_power(voltage2)

        # Check if resistor1's attributes were NOT updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were NOT updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

    # Test if resistors keep their attributes after an invalid input
    def test_calculate_power_resistor_attributes_after_invalid_input(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("MainCircuit", ("series", resistor1, resistor2))
        voltage = 6

        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage), 4)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

        with self.assertRaises(TypeError):
            main_circuit.calculate_power("6")

        # Check if resistor1's attributes were NOT updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were NOT updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

class TestCircuitPowerRollback(unittest.TestCase):
    # Test if both resistors retain their original None attributes after the second resistor overflows
    def test_calculate_power_rollback_preserves_none_attributes(self) -> None:
        resistor1 = Resistor("R1", 1e-200)
        resistor2 = Resistor("R2", 1)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage = 1.4e154

        # Call calculate_power() with overflow error
        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage)

        # Check if resistor1's attributes were NOT updated
        self.assertIsNone(resistor1.voltage)
        self.assertIsNone(resistor1.current)
        self.assertIsNone(resistor1.power)

        # Check if resistor2's attributes were NOT updated
        self.assertIsNone(resistor2.voltage)
        self.assertIsNone(resistor2.current)
        self.assertIsNone(resistor2.power)

    # Test if both resistors retain their previous calculations after the second resistor overflows
    def test_calculate_power_rollback_preserves_previous_attributes(self) -> None:
        resistor1 = Resistor("R1", 1e-200)
        resistor2 = Resistor("R2", 1)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage1 = 6
        voltage2 = 1.4e154

        # Perform valid call
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 36)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6e-200)
        self.assertAlmostEqual(resistor1.current, 6)
        self.assertAlmostEqual(resistor1.power, 3.6e-199)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 6)
        self.assertAlmostEqual(resistor2.current, 6)
        self.assertAlmostEqual(resistor2.power, 36)

        # Perform invalid call
        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage2)

        # Check if resistor1's attributes were preserved
        self.assertEqual(resistor1.voltage, 6e-200)
        self.assertEqual(resistor1.current, 6)
        self.assertEqual(resistor1.power, 3.6e-199)

        # Check if resistor2's attributes were preserved
        self.assertEqual(resistor2.voltage, 6)
        self.assertEqual(resistor2.current, 6)
        self.assertEqual(resistor2.power, 36)

    # Test if resistor attributes are updated after every successful call
    def test_calculate_power_success_updates_all_resistor_attributes(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2))
        voltage1 = 6
        voltage2 = 12
        voltage3 = 24

        # Perform valid call 1
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 4)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 4)
        self.assertAlmostEqual(resistor1.current, 2/3)
        self.assertAlmostEqual(resistor1.power, 8/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2)
        self.assertAlmostEqual(resistor2.current, 2/3)
        self.assertAlmostEqual(resistor2.power, 4/3)

        # Perform valid call 2
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage2), 16)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 8)
        self.assertAlmostEqual(resistor1.current, 4/3)
        self.assertAlmostEqual(resistor1.power, 32/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 4)
        self.assertAlmostEqual(resistor2.current, 4/3)
        self.assertAlmostEqual(resistor2.power, 16/3)

        # Perform valid call 3
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage3), 64)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 16)
        self.assertAlmostEqual(resistor1.current, 8/3)
        self.assertAlmostEqual(resistor1.power,  128/3)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 8)
        self.assertAlmostEqual(resistor2.current, 8/3)
        self.assertAlmostEqual(resistor2.power, 64/3)

    # Test if resistor attributes in a nested circuit are updated every successful call
    def test_calculate_power_nested_circuit_updates_attributes(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, ("series", resistor2, resistor3)))
        voltage1 = 6
        voltage2 = 12
        voltage3 = 24

        # Perform valid call 1
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 12)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3)
        self.assertAlmostEqual(resistor2.current, 1)
        self.assertAlmostEqual(resistor2.power, 3)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3)
        self.assertAlmostEqual(resistor3.current, 1)
        self.assertAlmostEqual(resistor3.power, 3)

        # Perform valid call 2
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage2), 48)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 12)
        self.assertAlmostEqual(resistor1.current, 2)
        self.assertAlmostEqual(resistor1.power, 24)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 6)
        self.assertAlmostEqual(resistor2.current, 2)
        self.assertAlmostEqual(resistor2.power, 12)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 6)
        self.assertAlmostEqual(resistor3.current, 2)
        self.assertAlmostEqual(resistor3.power, 12)

        # Perform valid call 3
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage3), 192)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 24)
        self.assertAlmostEqual(resistor1.current, 4)
        self.assertAlmostEqual(resistor1.power,  96)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 12)
        self.assertAlmostEqual(resistor2.current, 4)
        self.assertAlmostEqual(resistor2.power, 48)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 12)
        self.assertAlmostEqual(resistor3.current, 4)
        self.assertAlmostEqual(resistor3.power, 48)

    # Test if resistor attributes in nested circuit objects are updated every successful call
    def test_calculate_power_nested_circuit_object_updates_attributes(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)

        series_circuit = Circuit("Series Circuit", ("series", resistor2, resistor3))
        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, series_circuit))
        voltage1 = 6
        voltage2 = 12
        voltage3 = 24

        # Perform valid call 1
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 12)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 6)
        self.assertAlmostEqual(resistor1.current, 1)
        self.assertAlmostEqual(resistor1.power, 6)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3)
        self.assertAlmostEqual(resistor2.current, 1)
        self.assertAlmostEqual(resistor2.power, 3)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3)
        self.assertAlmostEqual(resistor3.current, 1)
        self.assertAlmostEqual(resistor3.power, 3)

        # Perform valid call 2
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage2), 48)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 12)
        self.assertAlmostEqual(resistor1.current, 2)
        self.assertAlmostEqual(resistor1.power, 24)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 6)
        self.assertAlmostEqual(resistor2.current, 2)
        self.assertAlmostEqual(resistor2.power, 12)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 6)
        self.assertAlmostEqual(resistor3.current, 2)
        self.assertAlmostEqual(resistor3.power, 12)

        # Perform valid call 3
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage3), 192)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 24)
        self.assertAlmostEqual(resistor1.current, 4)
        self.assertAlmostEqual(resistor1.power,  96)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 12)
        self.assertAlmostEqual(resistor2.current, 4)
        self.assertAlmostEqual(resistor2.power, 48)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 12)
        self.assertAlmostEqual(resistor3.current, 4)
        self.assertAlmostEqual(resistor3.power, 48)

    # Test if resistor attributes in a deeply nested circuit are updated every successful call
    def test_calculate_power_deeply_nested_circuit_updates_attributes(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        resistor3 = Resistor("R3", 3)
        resistor4 = Resistor("R4", 4)
        resistor5 = Resistor("R5", 2)

        series_circuit = Circuit("Series Circuit", ("series", resistor4, resistor5))
        parallel_circuit = Circuit("Parallel Circuit", ("parallel", resistor2, resistor3))
        main_circuit = Circuit("Main Circuit", ("series", resistor1, ("series", series_circuit, parallel_circuit)))

        voltage1 = 6
        voltage2 = 12
        voltage3 = 24

        # Perform valid call 1
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 8/3)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 8/3)
        self.assertAlmostEqual(resistor1.current, 4/9)
        self.assertAlmostEqual(resistor1.power, 32/27)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 2/3)
        self.assertAlmostEqual(resistor2.current, 2/9)
        self.assertAlmostEqual(resistor2.power, 4/27)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 2/3)
        self.assertAlmostEqual(resistor3.current, 2/9)
        self.assertAlmostEqual(resistor3.power, 4/27)

        # Check if resistor4's attributes were updated
        self.assertAlmostEqual(resistor4.voltage, 16/9)
        self.assertAlmostEqual(resistor4.current, 4/9)
        self.assertAlmostEqual(resistor4.power, 64/81)

        # Check if resistor5's attributes were updated
        self.assertAlmostEqual(resistor5.voltage, 8/9)
        self.assertAlmostEqual(resistor5.current, 4/9)
        self.assertAlmostEqual(resistor5.power, 32/81)

        # Perform valid call 2
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage2), 32/3)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 16/3)
        self.assertAlmostEqual(resistor1.current, 8/9)
        self.assertAlmostEqual(resistor1.power, 128/27)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 4/3)
        self.assertAlmostEqual(resistor2.current, 4/9)
        self.assertAlmostEqual(resistor2.power, 16/27)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 4/3)
        self.assertAlmostEqual(resistor3.current, 4/9)
        self.assertAlmostEqual(resistor3.power, 16/27)

        # Check if resistor4's attributes were updated
        self.assertAlmostEqual(resistor4.voltage, 32/9)
        self.assertAlmostEqual(resistor4.current, 8/9)
        self.assertAlmostEqual(resistor4.power, 256/81)

        # Check if resistor5's attributes were updated
        self.assertAlmostEqual(resistor5.voltage, 16/9)
        self.assertAlmostEqual(resistor5.current, 8/9)
        self.assertAlmostEqual(resistor5.power, 128/81)

        # Perform valid call 3
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage3), 128/3)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 32/3)
        self.assertAlmostEqual(resistor1.current, 32/18)
        self.assertAlmostEqual(resistor1.power, 512/27)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 8/3)
        self.assertAlmostEqual(resistor2.current, 8/9)
        self.assertAlmostEqual(resistor2.power, 64/27)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 8/3)
        self.assertAlmostEqual(resistor3.current, 8/9)
        self.assertAlmostEqual(resistor3.power, 64/27)

        # Check if resistor4's attributes were updated
        self.assertAlmostEqual(resistor4.voltage, 64/9)
        self.assertAlmostEqual(resistor4.current, 16/9)
        self.assertAlmostEqual(resistor4.power, 1024/81)

        # Check if resistor5's attributes were updated
        self.assertAlmostEqual(resistor5.voltage, 32/9)
        self.assertAlmostEqual(resistor5.current, 16/9)
        self.assertAlmostEqual(resistor5.power, 512/81)

    # Test if all resistors retain their previous calculations after a nested circuit overflows
    def test_calculate_power_nested_circuit_rollback(self) -> None:
        resistor1 = Resistor("R1", 1e-200)
        resistor2 = Resistor("R2", 1)
        resistor3 = Resistor("R3", 1)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, ("series", resistor2, resistor3)))
        voltage1 = 6
        voltage2 = 2.8e154

        # Trigger OverflowError
        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage2)

        # Check if resistor1's attributes were NOT updated
        self.assertIsNone(resistor1.voltage)
        self.assertIsNone(resistor1.current)
        self.assertIsNone(resistor1.power)

        # Check if resistor2's attributes were NOT updated
        self.assertIsNone(resistor2.voltage)
        self.assertIsNone(resistor2.current)
        self.assertIsNone(resistor2.power)

        # Check if resistor3's attributes were NOT updated
        self.assertIsNone(resistor3.voltage)
        self.assertIsNone(resistor3.current)
        self.assertIsNone(resistor3.power)

        # Perform valid call
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 18)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 3e-200)
        self.assertAlmostEqual(resistor1.current, 3)
        self.assertAlmostEqual(resistor1.power, 9e-200)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3)
        self.assertAlmostEqual(resistor2.current, 3)
        self.assertAlmostEqual(resistor2.power, 9)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3)
        self.assertAlmostEqual(resistor3.current, 3)
        self.assertAlmostEqual(resistor3.power, 9)

        # Trigger OverflowError
        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage2)

        # Check if resistor1's attributes were preserved
        self.assertEqual(resistor1.voltage, 3e-200)
        self.assertEqual(resistor1.current, 3)
        self.assertEqual(resistor1.power, 9e-200)

        # Check if resistor2's attributes were preserved
        self.assertEqual(resistor2.voltage, 3)
        self.assertEqual(resistor2.current, 3)
        self.assertEqual(resistor2.power, 9)

        # Check if resistor3's attributes were preserved
        self.assertEqual(resistor3.voltage, 3)
        self.assertEqual(resistor3.current, 3)
        self.assertEqual(resistor3.power, 9)

    # Test if all resistors retain their previous calculations after a nested circuit object overflows
    def test_calculate_power_nested_circuit_object_rollback(self) -> None:
        resistor1 = Resistor("R1", 1e-200)
        resistor2 = Resistor("R2", 1)
        resistor3 = Resistor("R3", 1)

        series_circuit = Circuit("Series Circuit", ("series", resistor2, resistor3))
        main_circuit = Circuit("Main Circuit", ("series", resistor1, series_circuit))
        voltage1 = 6
        voltage2 = 2.8e154

        # Trigger OverflowError
        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage2)

        # Check if resistor1's attributes were NOT updated
        self.assertIsNone(resistor1.voltage)
        self.assertIsNone(resistor1.current)
        self.assertIsNone(resistor1.power)

        # Check if resistor2's attributes were NOT updated
        self.assertIsNone(resistor2.voltage)
        self.assertIsNone(resistor2.current)
        self.assertIsNone(resistor2.power)

        # Check if resistor3's attributes were NOT updated
        self.assertIsNone(resistor3.voltage)
        self.assertIsNone(resistor3.current)
        self.assertIsNone(resistor3.power)

        # Perform valid call
        # Check total power
        self.assertAlmostEqual(main_circuit.calculate_power(voltage1), 18)

        # Check if resistor1's attributes were updated
        self.assertAlmostEqual(resistor1.voltage, 3e-200)
        self.assertAlmostEqual(resistor1.current, 3)
        self.assertAlmostEqual(resistor1.power, 9e-200)

        # Check if resistor2's attributes were updated
        self.assertAlmostEqual(resistor2.voltage, 3)
        self.assertAlmostEqual(resistor2.current, 3)
        self.assertAlmostEqual(resistor2.power, 9)

        # Check if resistor3's attributes were updated
        self.assertAlmostEqual(resistor3.voltage, 3)
        self.assertAlmostEqual(resistor3.current, 3)
        self.assertAlmostEqual(resistor3.power, 9)

        # Trigger OverflowError
        with self.assertRaises(OverflowError):
            main_circuit.calculate_power(voltage2)

        # Check if resistor1's attributes were preserved
        self.assertEqual(resistor1.voltage, 3e-200)
        self.assertEqual(resistor1.current, 3)
        self.assertEqual(resistor1.power, 9e-200)

        # Check if resistor2's attributes were preserved
        self.assertEqual(resistor2.voltage, 3)
        self.assertEqual(resistor2.current, 3)
        self.assertEqual(resistor2.power, 9)

        # Check if resistor3's attributes were preserved
        self.assertEqual(resistor3.voltage, 3)
        self.assertEqual(resistor3.current, 3)
        self.assertEqual(resistor3.power, 9)

class TestCircuitLaws(unittest.TestCase):
    # Test if circuit laws pass in a nested series-parallel circuit
    def test_check_circuit_laws_nested_series_parallel(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 6)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, ("parallel", resistor2, resistor3)))
        voltage = 12

        kvl_law, kcl_law = main_circuit.check_circuit_laws(voltage)

        self.assertEqual(kvl_law, "PASSED")
        self.assertEqual(kcl_law, "PASSED")

    # Test if KVL passes and KCL is N/A in a series-only circuit
    def test_check_circuit_laws_series_only(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 6)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("series", resistor1, resistor2, resistor3))
        voltage = 12

        kvl_law, kcl_law = main_circuit.check_circuit_laws(voltage)

        self.assertEqual(kvl_law, "PASSED")
        self.assertEqual(kcl_law, "N/A")

    # Test if KVL is N/A and KCL passes in a parallel-only circuit
    def test_check_circuit_laws_parallel_only(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 6)
        resistor3 = Resistor("R3", 3)

        main_circuit = Circuit("Main Circuit", ("parallel", resistor1, resistor2, resistor3))
        voltage = 12

        kvl_law, kcl_law = main_circuit.check_circuit_laws(voltage)

        self.assertEqual(kvl_law, "N/A")
        self.assertEqual(kcl_law, "PASSED")

    # Test if circuit laws pass in a Circuit with nested Circuit objects
    def test_check_circuit_laws_nested_circuit_objects(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 6)
        resistor3 = Resistor("R3", 3)

        parallel_circuit = Circuit("Parallel Circuit", ("parallel", resistor2, resistor3))
        main_circuit = Circuit("Main Circuit", ("series", resistor1, parallel_circuit))
        voltage = 12

        kvl_law, kcl_law = main_circuit.check_circuit_laws(voltage)

        self.assertEqual(kvl_law, "PASSED")
        self.assertEqual(kcl_law, "PASSED")
