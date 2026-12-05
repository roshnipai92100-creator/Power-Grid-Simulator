# Power Grid Simulator

A Python-based electrical circuit simulator designed to calculate and analyze electrical circuits using fundamental electrical engineering principles.

Power Grid Simulator is being developed with a focus on object-oriented programming, modular design, and accurate electrical calculations.

## Features

### Circuit Calculations
- Calculate equivalent resistance in series circuits.
- Calculate equivalent resistance in parallel circuits.
- Build combined series-parallel circuits.
- Dynamically combine components into nested circuits.
- Calculate voltage, current, and power for individual resistors.
- Calculate total circuit current and power.

### Object-Oriented Circuit Modeling
- `Resistor` class for representing individual resistors.
- `Circuit` class for representing series, parallel, and nested circuits.
- Support for nested circuits using tuples and other `Circuit` objects.
- Recursive calculations for complex circuit structures.
- Protection against invalid component configurations.

### Electrical Law Verification
- Kirchhoff's Voltage Law (KVL).
- Kirchhoff's Current Law (KCL).
- Conservation of Power.

### Visualization
- Circuit-related plotting functionality.
- Additional visualization features are planned for future releases.

## Technologies

- Python
- Object-Oriented Programming (OOP)
- Matplotlib
- mplcursors

## Project Structure

| File | Purpose |
|---|---|
| `resistor.py` | Resistor class and resistor calculations |
| `circuit.py` | Circuit class and nested circuit calculations |
| `combined.py` | Dynamic construction and analysis of combined circuits |
| `series.py` | Series circuit calculations |
| `parallel.py` | Parallel circuit calculations |
| `plotting.py` | Plotting and visualization functionality |
| `utils.py` | Shared utility functions and electrical law checks |
| `test_resistor.py` | Resistor class tests |
| `test_circuit.py` | Circuit class tests |

## Getting Started

### Requirements
- Python version compatible with the project configuration in `pyproject.toml`.
- Dependencies listed in the project configuration.

### Installation

Clone the repository:

```bash
git clone https://github.com/roshnipai92100-creator/Power-Grid-Simulator.git
```

Navigate into the project directory:

```bash
cd Power-Grid-Simulator
```

Install the project's dependencies according to its `pyproject.toml` configuration.

### Running the Simulator

Run the combined circuit simulator:

```bash
python combined.py
```

## Testing

The project includes tests for its core object-oriented components.

Run the test suite with:

```bash
python -m unittest discover
```

## Roadmap

- [x] Series circuit calculations
- [x] Parallel circuit calculations
- [x] Combined circuit calculations
- [x] Object-oriented resistor model
- [x] Object-oriented circuit model
- [x] Nested circuit support
- [x] Dynamic circuit construction
- [x] KVL and KCL verification
- [x] Conservation of Power verification
- [ ] Separate application logic from user interface
- [ ] Develop a graphical user interface (GUI)
- [ ] Improve circuit visualization
- [ ] Package the application for easy installation and distribution

## Releases

- **v0.5.0 — OOP Migration:** Transition toward an object-oriented circuit simulation engine.

See the [GitHub Releases](https://github.com/roshnipai92100-creator/Power-Grid-Simulator/releases) page for updates.

## License

See the [LICENSE](LICENSE) for licensing information.

---

**Coding Is a Tool, Not My Ceiling.**
