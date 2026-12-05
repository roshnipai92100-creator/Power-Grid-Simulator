# Import util functions
from utils import get_valid_number, check_power_conservation
from resistor import Resistor
from circuit import Circuit

MEASUREMENT_UNITS: dict[str, str] = {
    "voltage": 'V',
    "current": 'A',
    "power": 'W'
}

def get_component_selections(components: dict[str, Circuit | Resistor]) -> list[tuple[str, Circuit | Resistor]]:
    selected_components: list[tuple[str, Circuit | Resistor]] = []
    component_list = list(components.items())

    while len(selected_components) < 2:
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

        if not selected_components:
            resistor_choice: int = get_valid_number("Enter the 1st component: ", positive_only=True, int_only=True)
        else:
            resistor_choice: int = get_valid_number("Enter the 2nd component: ", positive_only=True, int_only=True)

        if resistor_choice > len(component_list):
            print("\nChoose a valid component number")
            continue
        elif component_list[resistor_choice - 1] in selected_components:
            print("\nComponent already chosen")
            continue
        selected_components.append(component_list[resistor_choice - 1])

    return selected_components

def combine_components(components: dict[str, Circuit | Resistor], selected_components: list[tuple[str, Circuit | Resistor]], group_number: int) -> None:
    while True:
        connection_type: str = input("\nEnter connection type (series or parallel, s/p for short): ").strip().lower()
        if connection_type == 's':
            connection_type = "series"
        elif connection_type == 'p':
            connection_type = "parallel"
        if connection_type not in ("series", "parallel"):
            print("\nPlease enter a valid connection type")
            print("Options: series, parallel")
            continue
        break

    group_name: str = f"Group {group_number}"

    new_circuit: Circuit = Circuit(group_name, (connection_type, selected_components[0][1], selected_components[1][1]))
    components.pop(selected_components[0][0])
    components.pop(selected_components[1][0])

    components[group_name] = new_circuit

def main() -> None:
    # Get source voltage and create list for resistor objects
    voltage: float | int = get_valid_number("Enter source voltage: ")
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
            if any(resistor_name == resistor.name for resistor in resistors):
                print("\nResistance name already taken")
                continue
            elif resistor_name == "":
                print("\nResistance name cannot be empty")
                continue
            elif len(resistor_name) > 12:
                print("\nResistance name cannot be longer than 12 characters")
                continue
            elif resistor_name.lower() in ("series", "parallel"):
                print("\nResistance name cannot be series or parallel")
                continue
            elif "group" in resistor_name.lower():
                print("\nResistance name cannot include group as it is used in systemic naming and will be confusing")
                continue
            elif resistor_name.isnumeric():
                print("\nResistance name cannot be just a number (must include letters/symbols)")
                continue

            resistor_value: float | int = get_valid_number(f"Enter resistance of {resistor_name}: ", positive_only=True)

            new_resistor: Resistor = Resistor(resistor_name, resistor_value)
            resistors.append(new_resistor)

            components[resistor_name] = new_resistor
            break

    group_number: int = 1

    while len(components) > 1:
        selected_components: list[tuple[str, Circuit | Resistor]] = get_component_selections(components)
        combine_components(components, selected_components, group_number)

        group_number += 1

    main_circuit: Circuit | Resistor = next(iter(components.values()))
    if isinstance(main_circuit, Resistor):
        equivalent_resistance: float | int = main_circuit.resistance
    elif isinstance(main_circuit, Circuit):
        equivalent_resistance: float | int = main_circuit.calculate_resistance()
    else:
        raise TypeError("\nComponents must be resistor or circuit objects")

    print(f"\nEquivalent Resistance: {equivalent_resistance:.3f} Ω")

    total_power: float | int = main_circuit.calculate_power(voltage)
    total_current: float | int = voltage / equivalent_resistance

    print("----------------------------------------------")
    print("Resistor     Voltage     Current     Power")
    print("----------------------------------------------")
    for resistor in resistors:
        resistor_name: str = resistor.name
        resistor_voltage: float | int = resistor.voltage
        resistor_current: float | int = resistor.current
        resistor_power: float | int = resistor.power

        print(f"{resistor_name:<13}", end='')
        print(f"{resistor_voltage:.2f} {MEASUREMENT_UNITS['voltage']}      ", end='')
        print(f"{resistor_current:.2f} {MEASUREMENT_UNITS['current']}      ", end='')
        print(f"{resistor_power:.2f} {MEASUREMENT_UNITS['power']}      ", end='')
        print()
    print("----------------------------------------------")

    source_power: float | int = voltage * total_current

    if isinstance(main_circuit, Circuit):
        kvl_law, kcl_law = main_circuit.check_circuit_laws(voltage)
    elif isinstance(main_circuit, Resistor):
        kvl_law, kcl_law = "N/A", "N/A"
    else:
        raise TypeError("\nComponents must be resistor or circuit objects")

    power_conservation: str = check_power_conservation(total_power, source_power)

    print(f"\nTotal Current: {total_current:.3f} A")
    print(f"\nKVL Law: {kvl_law}")
    print(f"KCL Law: {kcl_law}")
    print(f"Conservation of Power: {power_conservation}")

if __name__ == "__main__":
    main()