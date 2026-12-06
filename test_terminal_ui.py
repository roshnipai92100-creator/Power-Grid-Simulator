import unittest
from unittest.mock import patch

import circuit_operations as co
import combined

from resistor import Resistor
from circuit import Circuit

class TestGetConnectionType(unittest.TestCase):
    # Test valid series input
    def test_series_input(self) -> None:
        with patch("builtins.input", side_effect=["series"]):
            connection_type = combined.get_connection_type()

        self.assertEqual(connection_type, "series")

    # Test valid parallel input
    def test_parallel_input(self) -> None:
        with patch("builtins.input", side_effect=["parallel"]):
            connection_type = combined.get_connection_type()

        self.assertEqual(connection_type, "parallel")

    # Test valid short series input
    def test_short_series_input(self) -> None:
        with patch("builtins.input", side_effect=["s"]):
            connection_type = combined.get_connection_type()

        self.assertEqual(connection_type, "series")

    # Test valid short parallel input
    def test_short_parallel_input(self) -> None:
        with patch("builtins.input", side_effect=["p"]):
            connection_type = combined.get_connection_type()

        self.assertEqual(connection_type, "parallel")

    # Test invalid input at first then valid input
    def test_invalid_then_valid_input(self) -> None:
        with patch("builtins.input", side_effect=["hello", "s"]):
            connection_type = combined.get_connection_type()

        self.assertEqual(connection_type, "series")

class TestCombineComponents(unittest.TestCase):
    # Test how two resistors are combined in series
    def test_combine_two_resistors_in_series(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 4)

        components = {
            "R1": resistor1,
            "R2": resistor2
        }
        selected_components = [("R1", resistor1), ("R2", resistor2)]
        connection_type = "series"
        group_number = 1

        co.combine_components(components, selected_components, group_number, connection_type)

        self.assertNotIn("R1", components)
        self.assertNotIn("R2", components)
        self.assertIn("Group 1", components)
        self.assertIsInstance(components["Group 1"], Circuit)
        self.assertEqual(components["Group 1"].calculate_resistance(), 6)

    # Test how two resistors are combined in parallel
    def test_combine_two_resistors_in_parallel(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)

        components = {
            "R1": resistor1,
            "R2": resistor2
        }
        selected_components = [("R1", resistor1), ("R2", resistor2)]
        connection_type = "parallel"
        group_number = 1
        co.combine_components(components, selected_components, group_number, connection_type)

        self.assertNotIn("R1", components)
        self.assertNotIn("R2", components)
        self.assertIn("Group 1", components)
        self.assertIsInstance(components["Group 1"], Circuit)
        self.assertEqual(components["Group 1"].calculate_resistance(), 2)

    # Test how resistors and circuits are combined
    def test_combined_resistor_and_circuit(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 4)
        series_circuit = Circuit("Series Circuit", ("series", resistor1, resistor2))

        resistor3 = Resistor("R3", 6)

        components = {
            "Group 1": series_circuit,
            "R3": resistor3
        }
        selected_components = [("Group 1", series_circuit), ("R3", resistor3)]
        connection_type = "parallel"
        group_number = 2
        co.combine_components(components, selected_components, group_number, connection_type)

        self.assertNotIn("Group 1", components)
        self.assertNotIn("R3", components)
        self.assertIn("Group 2", components)
        self.assertIsInstance(components["Group 2"], Circuit)
        self.assertEqual(components["Group 2"].calculate_resistance(), 3)

    # Test if combining preserves unselected components
    def test_combine_preserves_unselected_components(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 4)
        resistor3 = Resistor("R3", 8)

        components = {
            "R1": resistor1,
            "R2": resistor2,
            "R3": resistor3
        }
        selected_components = [("R1", resistor1), ("R2", resistor2)]
        connection_type = "series"
        group_number = 1

        co.combine_components(components, selected_components, group_number, connection_type)

        self.assertNotIn("R1", components)
        self.assertNotIn("R2", components)
        self.assertIn("Group 1", components)
        self.assertIn("R3", components)
        self.assertIsInstance(components["Group 1"], Circuit)
        self.assertEqual(components["Group 1"].calculate_resistance(), 6)
        self.assertEqual(components["R3"].resistance, 8)
        self.assertEqual(set(components.keys()), {"R3", "Group 1"})

class TestCalculateCircuitResults(unittest.TestCase):
    # Test single resistor circuit results
    def test_single_resistor_circuit_results(self) -> None:
        resistor = Resistor("R1", 6)
        voltage = 12

        equivalent_resistance, total_power, total_current, kvl_law, kcl_law, power_conservation = co.calculate_circuit_results(resistor, voltage)

        self.assertAlmostEqual(equivalent_resistance, 6)
        self.assertAlmostEqual(total_power, 24)
        self.assertAlmostEqual(total_current, 2)
        self.assertEqual(kvl_law, "N/A")
        self.assertEqual(kcl_law, "N/A")
        self.assertEqual(power_conservation, "PASSED")

    # Test series circuit results
    def test_series_circuit_results(self) -> None:
        resistor1 = Resistor("R1", 2)
        resistor2 = Resistor("R2", 4)
        voltage = 12

        series_circuit = Circuit("Series Circuit", ("series", resistor1, resistor2))

        equivalent_resistance, total_power, total_current, kvl_law, kcl_law, power_conservation = co.calculate_circuit_results(series_circuit, voltage)

        self.assertAlmostEqual(equivalent_resistance, 6)
        self.assertAlmostEqual(total_power, 24)
        self.assertAlmostEqual(total_current, 2)
        self.assertEqual(kvl_law, "PASSED")
        self.assertEqual(kcl_law, "N/A")
        self.assertEqual(power_conservation, "PASSED")

    # Test parallel circuit results
    def test_parallel_circuit_results(self) -> None:
        resistor1 = Resistor("R1", 6)
        resistor2 = Resistor("R2", 3)
        voltage = 12

        parallel_circuit = Circuit("Parallel Circuit", ("parallel", resistor1, resistor2))

        equivalent_resistance, total_power, total_current, kvl_law, kcl_law, power_conservation = co.calculate_circuit_results(parallel_circuit, voltage)

        self.assertAlmostEqual(equivalent_resistance, 2)
        self.assertAlmostEqual(total_power, 72)
        self.assertAlmostEqual(total_current, 6)
        self.assertEqual(kvl_law, "N/A")
        self.assertEqual(kcl_law, "PASSED")
        self.assertEqual(power_conservation, "PASSED")
