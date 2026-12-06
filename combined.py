# Import util functions
from utils import get_valid_number
from resistor import Resistor
from circuit import Circuit, ConnectionType
import circuit_operations as co

MEASUREMENT_UNITS: dict[str, str] = {
    "voltage": 'V',
    "current": 'A',
    "power": 'W'
}


def get_component_selections(components: dict[str, Circuit | Resistor]) -> list[tuple[str, Circuit | Resistor]]:
    selected_names: list[str] = []
    component_list: list[tuple[str, Circuit | Resistor]] = list(components.items())

    while len(selected_names) < 2:
        print()
        for i, (name, component) in enumerate(component_list):
            if isinstance(component, Resistor):
                resistance: float | int = component.resistance
            elif isinstance(component, Circuit):
                resistance: float | int = component.calculate_resistance()
            else:
                raise TypeError("\nCircuit can only contain resistor or circuit objects")

            print(f"{i + 1}. {name} ({resistance:.3f} Ω)")
        print()

        while True:
            if not selected_names:
                resistor_choice: int = get_valid_number("Enter the 1st component: ", positive_only=True, int_only=True)
            else:
                resistor_choice: int = get_valid_number("Enter the 2nd component: ", positive_only=True, int_only=True)

            try:
                co.validate_component_selection(resistor_choice, selected_names, component_list)
            except ValueError as error:
                print(error)
                continue
            else:
                selected_names.append(component_list[resistor_choice - 1][0])
                break

    return co.get_selected_components(components, selected_names)

def get_connection_type() -> ConnectionType:
    while True:
        connection_type: str = input("\nEnter connection type (series or parallel, s/p for short): ")
        try:
            validated_connection_type: ConnectionType = co.validate_connection_type(connection_type)
        except ValueError as error:
            print(error)
            continue
        else:
            return validated_connection_type

def create_resistors() -> tuple[list[Resistor], dict[str, Circuit | Resistor]]:
    resistors: list[Resistor] = []

    # Create components dictionary to store groups and the resistors in them
    components: dict[str, Circuit | Resistor] = {}

    # Get the number of resistors
    number_of_resistors: int = get_valid_number("Enter number of resistors: ", positive_only=True, int_only=True)

    # Loop once for each resistor
    for _ in range(number_of_resistors):
        # Run until valid input
        while True:
            resistor_name: str = input("\nEnter resistance name: ").strip()
            resistor_value: float | int = get_valid_number(f"Enter resistance of {resistor_name}: ", positive_only=True)

            try:
                new_resistor: Resistor = co.create_resistor(resistor_name, resistor_value, resistors)
            except ValueError as error:
                print(error)
                continue
            else:
                resistors.append(new_resistor)

                components[resistor_name] = new_resistor
                break

    return resistors, components

def display_circuit_results(equivalent_resistance: float | int, total_power: float | int, total_current: float | int, kvl_law: str, kcl_law: str, power_conservation: str, resistors: list[Resistor]) -> None:
    print(f"\nEquivalent Resistance: {equivalent_resistance:.3f} Ω")

    print("----------------------------------------------")
    print("Resistor     Voltage     Current     Power")
    print("----------------------------------------------")
    for resistor in resistors:
        resistor_name: str = resistor.name

        if resistor.voltage is None or resistor.current is None or resistor.power is None:
            raise RuntimeError("\nResistor attributes not updated")

        resistor_voltage: float | int = resistor.voltage
        resistor_current: float | int = resistor.current
        resistor_power: float | int = resistor.power

        print(f"{resistor_name:<13}", end='')
        print(f"{resistor_voltage:.2f} {MEASUREMENT_UNITS['voltage']}      ", end='')
        print(f"{resistor_current:.2f} {MEASUREMENT_UNITS['current']}      ", end='')
        print(f"{resistor_power:.2f} {MEASUREMENT_UNITS['power']}      ", end='')
        print()
    print("----------------------------------------------")

    print(f"\nTotal Power: {total_power:.3f} W")
    print(f"Total Current: {total_current:.3f} A")
    print(f"\nKVL Law: {kvl_law}")
    print(f"KCL Law: {kcl_law}")
    print(f"Conservation of Power: {power_conservation}")

def main() -> None:
    # Get source voltage and create list for resistor objects
    voltage: float | int = get_valid_number("Enter source voltage: ")

    resistors, components = create_resistors()

    group_number: int = 1

    while len(components) > 1:
        selected_components: list[tuple[str, Circuit | Resistor]] = get_component_selections(components)

        connection_type: ConnectionType = get_connection_type()
        co.combine_components(components, selected_components, group_number, connection_type)

        group_number += 1

    main_circuit: Circuit | Resistor = next(iter(components.values()))

    equivalent_resistance, total_power, total_current, kvl_law, kcl_law, power_conservation = co.calculate_circuit_results(main_circuit, voltage)

    display_circuit_results(equivalent_resistance, total_power, total_current, kvl_law, kcl_law, power_conservation, resistors)

if __name__ == "__main__":
    main()