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
- Validation of circuit components and configurations.

### Electrical Law Verification

- Kirchhoff's Voltage Law (KVL).
- Kirchhoff's Current Law (KCL).
- Conservation of Power.

### AC Calculations

- Calculate instantaneous AC values.
- Calculate RMS values.
- Calculate signal periods.
- Generate AC waveforms.

### Visualization

- Circuit-related plotting functionality.
- Additional visualization features are planned for future releases.

## Technologies

- Python
- Object-Oriented Programming (OOP)
- Matplotlib
- mplcursors
- `unittest` for automated testing

## Project Structure

| File | Purpose |
|---|---|
| `resistor.py` | Resistor class and resistor calculations |
| `circuit.py` | Circuit class and nested circuit calculations |
| `circuit_operations.py` | Circuit creation, combination, validation, and result calculations |
| `combined.py` | Terminal-based interface for dynamically constructing circuits |
| `series.py` | Series circuit calculations |
| `parallel.py` | Parallel circuit calculations |
| `ac.py` | AC calculations and waveform generation |
| `plotting.py` | Plotting and visualization functionality |
| `utils.py` | Shared input validation and electrical law checks |
| `test_resistor.py` | Resistor class tests |
| `test_circuit.py` | Circuit class tests |
| `test_terminal_ui.py` | Terminal interface and circuit operation tests |
| `test_utils.py` | Circuit law and AC calculation tests |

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

Run the terminal-based combined circuit simulator:

```bash
python combined.py
```

## Testing

The project uses Python's built-in `unittest` framework.

Run the full test suite with:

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
- [x] AC calculations and waveform generation
- [x] Separation of circuit operations from the terminal interface
- [ ] Develop a graphical user interface (GUI)
- [ ] Implement a structured circuit builder
- [ ] Implement a drag-and-drop visual circuit builder
- [ ] Improve circuit visualization
- [ ] Package the application for easy installation and distribution

## Releases

- **Latest: v0.6.0 — Codebase Refactoring and Cleanup:** Improved project organization and separation of circuit operations from the terminal interface.

See the [GitHub Releases](https://github.com/roshnipai92100-creator/Power-Grid-Simulator/releases) page for updates and older releases.

## License

See the [LICENSE](https://github.com/roshnipai92100-creator/Power-Grid-Simulator/blob/main/LICENSE) for licensing information.

---

**Coding Is a Tool, Not My Ceiling.**
