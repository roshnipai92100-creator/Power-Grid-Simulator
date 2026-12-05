# Import from utils.py
from utils import get_valid_number, check_kcl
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
        main_circuit: Circuit = Circuit("Main Circuit", ("parallel",) + tuple(resistors))

        total_resistance: float | int = main_circuit.calculate_resistance()
        total_power: float | int = main_circuit.calculate_power(voltage)
        total_current: float | int = voltage / total_resistance

        resistor_currents: list[float | int] = [resistor.current for resistor in resistors]

        print(f"\nEquivalent resistance: {total_resistance:.3f} Ω")
        print(f"Total current: {total_current:.3f} A")
        print(f"Total power: {total_power:.3f}\n")

        for index, resistor_current in enumerate(resistor_currents, start=1):
            print(f"Current through R{index}: {resistor_current:.3f} A")



        kcl_law: str = check_kcl(total_current, sum(resistor_currents))
        print(f"\nKCL verification: {kcl_law}")
    except ValueError as error:
        print(error)
    except OverflowError as error:
        print(error)

if __name__ == '__main__':
    main()