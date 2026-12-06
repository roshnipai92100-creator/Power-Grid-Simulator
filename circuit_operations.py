# Class imports
from resistor import Resistor
from circuit import Circuit, ConnectionType

# Utils import
from utils import check_power_conservation

def validate_component_selection(resistor_choice: int, selected_names: list[str], component_list: list[tuple[str, Circuit | Resistor]]) -> None:
    if resistor_choice > len(component_list) or resistor_choice < 1:
        raise ValueError("\nChoose a valid component number")
    elif component_list[resistor_choice - 1][0] in selected_names:
        raise ValueError("\nComponent already chosen")

def get_selected_components(components: dict[str, Circuit | Resistor], selected_names: list[str]) -> list[tuple[str, Circuit | Resistor]]:
    selected_components: list[tuple[str, Circuit | Resistor]] = []

    for name in selected_names:
        # Could raise KeyError (improve later)
        selected_components.append((name, components[name]))

    return selected_components

def validate_connection_type(connection_type: str) -> ConnectionType:
    connection_type = connection_type.strip().lower()

    if connection_type == 's':
        connection_type = "series"
    elif connection_type == 'p':
        connection_type = "parallel"
    if connection_type not in ("series", "parallel"):
        raise ValueError("\nInvalid connection type\nOptions: series, parallel (s/p for short)")

    return connection_type

def combine_components(components: dict[str, Circuit | Resistor], selected_components: list[tuple[str, Circuit | Resistor]], group_number: int, connection_type: ConnectionType) -> None:
    group_name: str = f"Group {group_number}"

    new_circuit: Circuit = Circuit(group_name, (connection_type, selected_components[0][1], selected_components[1][1]))
    components.pop(selected_components[0][0])
    components.pop(selected_components[1][0])

    components[group_name] = new_circuit

def calculate_circuit_results(circuit: Circuit | Resistor, voltage: float | int) -> tuple[float | int, float | int, float | int, str, str, str]:
    if isinstance(circuit, Resistor):
        equivalent_resistance: float | int = circuit.resistance
        kvl_law, kcl_law = "N/A", "N/A"
    elif isinstance(circuit, Circuit):
        equivalent_resistance: float | int = circuit.calculate_resistance()
        kvl_law, kcl_law = circuit.check_circuit_laws(voltage)
    else:
        raise TypeError("\nComponents must be resistor or circuit objects")

    total_power: float | int = circuit.calculate_power(voltage)
    total_current: float | int = voltage / equivalent_resistance

    source_power: float | int = voltage * total_current

    power_conservation: str = check_power_conservation(total_power, source_power)

    return equivalent_resistance, total_power, total_current, kvl_law, kcl_law, power_conservation

def validate_resistor_name(resistor_name: str, resistors: list[Resistor]) -> None:
    if resistor_name == "":
        raise ValueError("\nResistance name cannot be empty")
    elif any(resistor_name.upper() == resistor.name.upper() for resistor in resistors):
        raise ValueError("\nResistance name already taken")
    elif len(resistor_name) > 12:
        raise ValueError("\nResistance name cannot be longer than 12 characters")
    elif resistor_name.lower() in ("series", "parallel"):
        raise ValueError("\nResistance name cannot be series or parallel")
    elif "group" in resistor_name.lower():
        raise ValueError("\nResistance name cannot include group as it is used in systematic naming and will be confusing")
    elif resistor_name.isnumeric():
        raise ValueError("\nResistance name cannot be just a number (must include letters/symbols)")

def create_resistor(resistor_name: str, resistor_value: float | int, resistors: list[Resistor]) -> Resistor:
    validate_resistor_name(resistor_name, resistors)

    return Resistor(resistor_name, resistor_value)


