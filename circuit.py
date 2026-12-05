# Imports
import math
from resistor import Resistor
from typing import Literal
from utils import check_kvl, check_kcl

# Type Aliases
type ConnectionType = Literal["series", "parallel"]
type NestedCircuit = tuple[ConnectionType, CircuitComponent, CircuitComponent, *tuple[CircuitComponent, ...]]
type CircuitComponent = Resistor | Circuit | NestedCircuit
type ResistorAttributes = tuple[float | int | None, float | int | None, float | int | None]

class Circuit:
    """
    Represents an electrical circuit with resistors and nested connections.

    Supports series and parallel connections, including combinations of both.
    Can calculate the equivalent resistance of the entire circuit.

    Attributes:
        name (str): Name of the circuit
        components (NestedCircuit): The resistors and connections that make up the circuit (must contain at least 2 resistors/circuits)
    """
    def __init__(self, name: str, components: NestedCircuit) -> None:
        """
        Takes in name and components and creates a new circuit.

        Supports series and parallel connections, including combinations of both.

        Args:
            name (str): Name of the circuit
            components (NestedCircuit): The resistors and connections that make up the circuit
        """
        # Checks
        if not isinstance(name, str):
            raise TypeError("\nCircuit name must be a string")
        if len(name.strip()) == 0:
            raise ValueError("\nCircuit name must contain at least one character")
        if not isinstance(components, tuple):
            raise TypeError("\nComponents must be a tuple")

        seen_names: set[str] = set()
        self._validate_components(components, seen_names)

        self.name: str = name
        self._components: NestedCircuit = components

    # String formatting
    def __str__(self) -> str:
        """
        Formats the circuit as a string.

        Returns:
            str: An f-string that includes the name and number of resistors in the circuit
        """
        number_of_resistors: int = self._count_resistors(self.components)
        return f"{self.name}: {number_of_resistors} resistor{'s' if number_of_resistors != 1 else ''}"

    def __setattr__(self, name: str, value: object) -> None:
        if name == "_components" and hasattr(self, "_components"):
            raise AttributeError("\nCircuit components cannot be changed after creation")
        elif name == "name" and hasattr(self, "name"):
            raise AttributeError("\nCircuit name cannot be changed after creation")
        else:
            object.__setattr__(self, name, value)

    def __delattr__(self, name: str) -> None:
        if name == "_components":
            raise AttributeError("\nCircuit components cannot be deleted")
        elif name == "name":
            raise AttributeError("\nCircuit name cannot be deleted")
        else:
            object.__delattr__(self, name)

    @property
    def components(self) -> NestedCircuit:
        return self._components

    # Calculate the total resistance
    def calculate_resistance(self) -> float | int:
        """
        Calculates the equivalent resistance of the circuit.

        Calls helper function _calculate_resistance() to do calculations.

        Returns:
            float | int: The equivalent resistance of the circuit
        """
        total_resistance: float | int = self._calculate_resistance(self.components)

        return total_resistance

    # Helper function for validating components
    def _validate_components(self, components: CircuitComponent, seen_names: set[str]) -> None:
        """
        Recursively validates the resistors of the circuit.

        Args:
            components (CircuitComponent): The resistors and connections that make up the circuit
            seen_names (set[str]): Set of names that have been seen
        """
        if isinstance(components, Resistor):
            if components.name in seen_names:
                raise ValueError("\nResistors names must be unique")
            seen_names.add(components.name)
        elif isinstance(components, tuple):
            if len(components) < 3:
                raise ValueError("\nComponents must contain at least 2 components")
            if components[0] not in ("series", "parallel"):
                raise ValueError("\nConnection type must be series or parallel")

            for component in components[1:]:
                self._validate_components(component, seen_names)
        elif isinstance(components, Circuit):
            self._validate_components(components.components, seen_names)
        else:
            raise TypeError("\nComponents must contain either Resistors or Nested Circuits")

    # Count the number of resistors (useful for formatting)
    def _count_resistors(self, components: CircuitComponent) -> int:
        """
        Recursively counts the number of resistors in the circuit.

        Args:
            components (CircuitComponent): The resistors and connections that make up the circuit

        Returns:
            int: Number of resistors in the circuit
        """
        count: int = 0
        if isinstance(components, Resistor):
            count += 1
        elif isinstance(components, tuple):
            for component in components[1:]:
                count += self._count_resistors(component)
        elif isinstance(components, Circuit):
            count += self._count_resistors(components.components)
        else:
            raise TypeError("\nComponents must contain either Resistors, Tuples, or Circuits")

        return count

    # Gets all the resistors in a component and returns it as a list
    def _get_resistors(self, components: CircuitComponent) -> list[Resistor]:
        resistors: list[Resistor] = []
        if isinstance(components, Resistor):
            resistors.append(components)
        elif isinstance(components, tuple):
            for component in components[1:]:
                resistors.extend(self._get_resistors(component))
        elif isinstance(components, Circuit):
            resistors.extend(self._get_resistors(components.components))
        else:
            raise TypeError("\nComponents must contain either Resistors, Tuples, or Circuits")

        return resistors

    # Helper function for calculate_resistance() (does most of calculations)
    def _calculate_resistance(self, components: CircuitComponent) -> float | int:
        """
        Helper function to recursively calculate the equivalent resistance of the circuit.

        Args:
            components (CircuitComponent): The resistors and connections that make up the circuit

        Returns:
            float | int: The equivalent resistance of the circuit
        """
        if isinstance(components, Resistor):
            return components.resistance
        elif isinstance(components, tuple):
            equivalent_resistances: list[float | int] = []
            for component in components[1:]:
                equivalent_resistances.append(self._calculate_resistance(component))

            if components[0] == "series":
                return sum(equivalent_resistances)
            elif components[0] == "parallel":
                equivalent_resistance = 1 / sum(1 / resistance for resistance in equivalent_resistances)
                return equivalent_resistance
            else:
                raise ValueError("\nConnection type must be series or parallel")
        elif isinstance(components, Circuit):
            return self._calculate_resistance(components.components)
        else:
            raise TypeError("\nComponents must contain either Resistors or Nested Circuits")

    # Runs power calculations for each resistor
    def calculate_power(self, voltage: float | int) -> float | int:
        """
        Calculates the power and updates the voltage, current, and power attributes of each resistor in the circuit.

        If an exception occurs during circuit calculations, all resistor attributes (voltage, current, and power) are restored to their original pre-call values.

        Args:
            voltage (float | int): Voltage supplied to the entire circuit

        Returns:
            float | int: The equivalent power of the circuit

        Raises:
            TypeError: If voltage is not an integer or float.
            ValueError: If voltage is not a number (NaN).
            OverflowError: If voltage is infinite or a calculation overflows.
        """
        # Check voltage input
        if type(voltage) not in (int, float):
            raise TypeError("\nVoltage must be a number")
        if math.isnan(voltage):
            raise ValueError("\nVoltage must be a valid number")
        if math.isinf(voltage):
            raise OverflowError("\nVoltage cannot be infinity")

        # Store original attributes in case of exception
        original_attributes: dict[Resistor, ResistorAttributes] = {}
        resistors: list[Resistor] = self._get_resistors(self.components)
        for resistor in resistors:
            original_values: ResistorAttributes = (resistor.voltage, resistor.current, resistor.power)
            original_attributes[resistor] = original_values

        try:
            total_power: float | int = self._calculate_circuit(self.components, voltage)
            return total_power
        except Exception:
            for resistor, attributes in original_attributes.items():
                resistor.voltage, resistor.current, resistor.power = attributes

            raise

    # Helper function for calculate_power that calculates the power of a component
    def _calculate_circuit(self, components: CircuitComponent, voltage: float | int) -> float | int:
        if isinstance(components, Resistor):
            power: float | int  = components.calculate_power(voltage)
            return power
        elif isinstance(components, tuple):
            if components[0] == "series":
                total_current: float | int = voltage / self._calculate_resistance(components)
                total_power: float | int = 0

                for component in components[1:]:
                    equivalent_resistance: float | int  = self._calculate_resistance(component)
                    voltage_drop: float | int = total_current * equivalent_resistance
                    power: float | int = self._calculate_circuit(component, voltage_drop)

                    total_power += power

                return total_power

            elif components[0] == "parallel":
                total_power: float | int = 0

                for component in components[1:]:
                    power: float | int = self._calculate_circuit(component, voltage)
                    total_power += power

                return total_power

            else:
                raise ValueError("\nConnection type must be series or parallel")

        elif isinstance(components, Circuit):
            return self._calculate_circuit(components.components, voltage)

        else:
            raise TypeError("\nComponent must contain either a Resistor, Circuit, or Nested Circuit Tuple")

    # Method to check circuit laws
    def check_circuit_laws(self, voltage: float | int) -> tuple[str, str]:
        """
        Checks KVL and KCL throughout the circuit.

        Args:
            voltage (float | int): Voltage supplied to the entire circuit

        Returns:
            tuple[str, str]: Two strings on whether KVL and KCL each passed or failed
        """
        kvl_checks: list[str] = []
        kcl_checks: list[str] = []

        def assign_resistance(subcomponent: CircuitComponent) -> float | int:
            if isinstance(subcomponent, tuple):
                subcomponent_resistance: float | int = Circuit("Temporary Circuit", subcomponent).calculate_resistance()
                return subcomponent_resistance
            elif isinstance(subcomponent, Circuit):
                subcomponent_resistance: float | int = subcomponent.calculate_resistance()
                return subcomponent_resistance
            elif isinstance(subcomponent, Resistor):
                subcomponent_resistance: float | int = subcomponent.resistance
                return subcomponent_resistance
            else:
                raise TypeError("\nComponent must contain either a Resistor, Circuit, or Nested Circuit Tuple")

        def check_component(component: CircuitComponent, component_voltage: float | int) -> None:
            if isinstance(component, Resistor):
                return
            elif isinstance(component, tuple):
                connection_type: ConnectionType = component[0]
                equivalent_resistance: float | int = Circuit("Temporary Circuit", component).calculate_resistance()
                total_current: float | int = component_voltage / equivalent_resistance

                if connection_type == "series":
                    voltage_drops: list[float | int] = []
                    for subcomponent in component[1:]:
                        subcomponent_resistance = assign_resistance(subcomponent)

                        voltage_drop: float | int = total_current * subcomponent_resistance
                        voltage_drops.append(voltage_drop)

                        check_component(subcomponent, voltage_drop)

                    total_voltage_drop: float | int = sum(voltage_drops)
                    kvl_checks.append(check_kvl(component_voltage, total_voltage_drop))

                elif connection_type == "parallel":
                    current_changes: list[float | int] = []
                    for subcomponent in component[1:]:
                        subcomponent_resistance: float | int = assign_resistance(subcomponent)

                        current_change: float | int = component_voltage / subcomponent_resistance
                        current_changes.append(current_change)

                        check_component(subcomponent, component_voltage)

                    total_current_change: float | int = sum(current_changes)
                    kcl_checks.append(check_kcl(total_current, total_current_change))

                else:
                    raise ValueError("\nConnection type must be series or parallel")

            elif isinstance(component, Circuit):
                check_component(component._components, component_voltage)

            else:
                raise TypeError("\nComponent must contain either a Resistor, Circuit, or Nested Circuit Tuple")

        check_component(self, voltage)

        if not kvl_checks:
            kvl_law = "N/A"
        elif all(kvl_check == "PASSED" for kvl_check in kvl_checks):
            kvl_law = "PASSED"
        else:
            kvl_law = "FAILED"

        if not kcl_checks:
            kcl_law = "N/A"
        elif all(kcl_check == "PASSED" for kcl_check in kcl_checks):
            kcl_law = "PASSED"
        else:
            kcl_law = "FAILED"

        return kvl_law, kcl_law
