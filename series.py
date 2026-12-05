# Imports
from utils import get_valid_number, check_kvl
from resistor import Resistor
from circuit import Circuit

def main() -> None:
    # Get source voltage and resistors
    voltage: float | int = get_valid_number("Enter source voltage: ")
    resistors: list[Resistor] = []

    # Get the number of resistors
    number_of_resistors: int = get_valid_number("Enter number of resistors: ", positive_only=True, int_only=True)

    for i in range(number_of_resistors):
        resistance: float | int = get_valid_number(f"Enter resistance of R{i + 1}: ", positive_only=True)
        resistor: Resistor = Resistor(f"R{i + 1}", resistance)
        resistors.append(resistor)

    # Calculations + Outputs (print statements)
    try:
        main_circuit: Circuit = Circuit("Main Circuit", ("series",) + tuple(resistors))

        total_resistance: float | int = main_circuit.calculate_resistance()
        total_power: float | int = main_circuit.calculate_power(voltage)
        total_current: float | int = resistors[0].current
        voltage_drops: list[float | int] = [resistor.voltage for resistor in resistors]

        total_voltage_drop: float | int = sum(voltage_drops)

        print(f"\nTotal resistance: {total_resistance:.3f} Ω")
        print(f"Total current: {total_current:.3f} A")
        print(f"Total power: {total_power:.3f} W\n")

        for index, voltage_drop in enumerate(voltage_drops, start=1):
            print(f"Voltage drop of R{index}: {voltage_drop:.3f} V")

        print(f"\nTotal voltage drop: {total_voltage_drop:.3f} V")

        kvl_law: str = check_kvl(voltage, total_voltage_drop)
        print(f"\nKVL verification: {kvl_law}")
    except ValueError as error:
        print(error)
    except OverflowError as error:
        print(error)

if __name__ == '__main__':
    main()