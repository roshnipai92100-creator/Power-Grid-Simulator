# Import unittest to test circuit calculators
import unittest
# Import utils.py and ac.py
import utils
import ac

# Test if circuit laws are followed
class TestCircuitLaws(unittest.TestCase):
    # Check if KVL passes with correct values
    def test_circuit_laws_kvl_correct_voltage_drops(self) -> None:
        voltage = 12
        total_voltage_drop = 12

        kvl_law = utils.check_kvl(voltage, total_voltage_drop)

        self.assertEqual(kvl_law, "PASSED")

    # Check if KVL fails with incorrect values
    def test_circuit_laws_kvl_incorrect_voltage_drops(self) -> None:
        voltage = 12
        total_voltage_drop = 10

        kvl_law = utils.check_kvl(voltage, total_voltage_drop)

        self.assertEqual(kvl_law, "FAILED")

    # Check if KVL passes with precision error within tolerance
    def test_circuit_laws_kvl_within_tolerance(self) -> None:
        voltage = 12
        total_voltage_drop = 12.0000005
        tolerance = 1e-6

        kvl_law = utils.check_kvl(voltage, total_voltage_drop, tolerance)

        self.assertEqual(kvl_law, "PASSED")

    # Check if KVL fails with precision error outside tolerance
    def test_circuit_laws_kvl_outside_tolerance(self) -> None:
        voltage = 12
        total_voltage_drop = 12.000002
        tolerance = 1e-6

        kvl_law = utils.check_kvl(voltage, total_voltage_drop, tolerance)

        self.assertEqual(kvl_law, "FAILED")

    # Check if KVL passes with 0 voltage
    def test_circuit_laws_kvl_zero_voltage(self) -> None:
        voltage = 0
        total_voltage_drop = 0

        kvl_law = utils.check_kvl(voltage, total_voltage_drop)

        self.assertEqual(kvl_law, "PASSED")

    # Check if KVL is not applicable when total_voltage_drop is None
    def test_circuit_laws_kvl_not_applicable(self) -> None:
        voltage = 12
        total_voltage_drop = None

        kvl_law = utils.check_kvl(voltage, total_voltage_drop)

        self.assertEqual(kvl_law, "N/A")

    # Check if KCL passes with correct values
    def test_circuit_laws_kcl_correct_current_split(self) -> None:
        total_current = 5
        total_current_change = 5

        kcl_law = utils.check_kcl(total_current, total_current_change)

        self.assertEqual(kcl_law, "PASSED")

    # Check if KCL fails with incorrect values
    def test_circuit_laws_kcl_incorrect_current_split(self) -> None:
        total_current = 5
        total_current_change = 4

        kcl_law = utils.check_kcl(total_current, total_current_change)

        self.assertEqual(kcl_law, "FAILED")

    # Check if KCL passes with precision error within tolerance
    def test_circuit_laws_kcl_within_tolerance(self) -> None:
        total_current = 5
        total_current_change = 5.0000005
        tolerance = 1e-6

        kcl_law = utils.check_kcl(total_current, total_current_change, tolerance)

        self.assertEqual(kcl_law, "PASSED")

    # Check if KCL fails with precision error outside tolerance
    def test_circuit_laws_kcl_outside_tolerance(self) -> None:
        total_current = 5
        total_current_change = 5.000002
        tolerance = 1e-6

        kcl_law = utils.check_kcl(total_current, total_current_change, tolerance)

        self.assertEqual(kcl_law, "FAILED")

    # Check if KCL passes with 0 current
    def test_circuit_laws_kcl_zero_current(self) -> None:
        total_current = 0
        total_current_change = 0

        kcl_law = utils.check_kcl(total_current, total_current_change)

        self.assertEqual(kcl_law, "PASSED")

    # Check if KCL is not applicable when total_current_change is None
    def test_circuit_laws_kcl_not_applicable(self) -> None:
        total_current = 5
        total_current_change = None

        kcl_law = utils.check_kcl(total_current, total_current_change)

        self.assertEqual(kcl_law, "N/A")

    # Check if power conservation passes with correct values
    def test_circuit_laws_power_correct_power(self) -> None:
        total_power = 36
        source_power = 36

        power_conservation = utils.check_power_conservation(total_power, source_power)

        self.assertEqual(power_conservation, "PASSED")

    # Check if power conservation fails with incorrect values
    def test_circuit_laws_power_incorrect_power(self) -> None:
        total_power = 36
        source_power = 30

        power_conservation = utils.check_power_conservation(total_power, source_power)

        self.assertEqual(power_conservation, "FAILED")

    # Check if power conservation passes with precision error within tolerance
    def test_circuit_laws_power_within_tolerance(self) -> None:
        total_power = 36
        source_power = 36.0000005
        tolerance = 1e-6

        power_conservation = utils.check_power_conservation(total_power, source_power, tolerance)

        self.assertEqual(power_conservation, "PASSED")

    # Check if power conservation fails with precision error outside tolerance
    def test_circuit_laws_power_outside_tolerance(self) -> None:
        total_power = 36
        source_power = 36.000002
        tolerance = 1e-6

        power_conservation = utils.check_power_conservation(total_power, source_power, tolerance)

        self.assertEqual(power_conservation, "FAILED")

    # Check if power conservation passes with 0 power
    def test_circuit_laws_power_zero_power(self) -> None:
        total_power = 0
        source_power = 0

        power_conservation = utils.check_power_conservation(total_power, source_power)

        self.assertEqual(power_conservation, "PASSED")

# Test instantaneous value function
class TestCalculateInstantaneousValue(unittest.TestCase):
    # Test calculations when time = 0 (beginning of cycle)
    def test_instantaneous_value_beginning(self) -> None:
        peak_value = 10
        frequency = 60
        time = 0

        instantaneous_value = ac.calculate_instantaneous_value(peak_value, frequency, time)

        self.assertAlmostEqual(instantaneous_value, 0)

    # Test calculations at quarter-cycle
    def test_instantaneous_value_quarter(self) -> None:
        peak_value = 10
        frequency = 60
        time = 1/240

        instantaneous_value = ac.calculate_instantaneous_value(peak_value, frequency, time)

        self.assertAlmostEqual(instantaneous_value, 10)

    # Test calculations at half-cycle
    def test_instantaneous_value_half(self) -> None:
        peak_value = 10
        frequency = 60
        time = 1/120

        instantaneous_value = ac.calculate_instantaneous_value(peak_value, frequency, time)

        self.assertAlmostEqual(instantaneous_value, 0)

    # Test calculations at three-quarter-cycle
    def test_instantaneous_value_three_quarter(self) -> None:
        peak_value = 10
        frequency = 60
        time = 1/80

        instantaneous_value = ac.calculate_instantaneous_value(peak_value, frequency, time)

        self.assertAlmostEqual(instantaneous_value, -10)

    # Test if ValueError is raised when peak_value = 0
    def test_instantaneous_value_zero_peak_value(self) -> None:
        peak_value = 0
        frequency = 60
        time = 0

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time)

    # Test if ValueError is raised when peak_value is negative
    def test_instantaneous_value_negative_peak_value(self) -> None:
        peak_value = -10
        frequency = 60
        time = 0

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time)

    # Test if ValueError is raised when peak_value is NaN or inf
    def test_instantaneous_value_invalid_peak_value(self) -> None:
        peak_value1 = float("nan")
        peak_value2 = float("inf")
        peak_value3 = float("-inf")

        frequency = 60
        time = 0

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value1, frequency, time)
        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value2, frequency, time)
        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value3, frequency, time)

    # Test if ValueError is raised when frequency = 0
    def test_instantaneous_value_zero_frequency(self) -> None:
        peak_value = 10
        frequency = 0
        time = 0

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time)

    # Test if ValueError is raised when frequency is negative
    def test_instantaneous_value_negative_frequency(self) -> None:
        peak_value = 10
        frequency = -60
        time = 0

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time)

    # Test if ValueError is raised when frequency is NaN or inf
    def test_instantaneous_value_invalid_frequency(self) -> None:
        peak_value = 10

        frequency1 = float("nan")
        frequency2 = float("inf")
        frequency3 = float("-inf")

        time = 0

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency1, time)
        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency2, time)
        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency3, time)

    # Test if ValueError is raised when time is negative
    def test_instantaneous_value_negative_time(self) -> None:
        peak_value = 10
        frequency = 60
        time = -1/120

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time)

    # Test if ValueError is raised when time is NaN or inf
    def test_instantaneous_value_invalid_time(self) -> None:
        peak_value = 10
        frequency = 60

        time1 = float("nan")
        time2 = float("inf")
        time3 = float("-inf")

        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time1)
        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time2)
        with self.assertRaises(ValueError):
            ac.calculate_instantaneous_value(peak_value, frequency, time3)

    # Test if peak current is reached at quarter-cycle
    def test_instantaneous_value_quarter_peak_current(self) -> None:
        peak_current = 5
        frequency = 60
        time = 1/240

        instantaneous_current = ac.calculate_instantaneous_value(peak_current, frequency, time)

        self.assertAlmostEqual(instantaneous_current, peak_current)

# Test calculate RMS (Root Mean Square) function
class TestCalculateRMS(unittest.TestCase):
    # Test calculations for normal voltage
    def test_calculate_rms_voltage(self) -> None:
        peak_voltage = 100

        rms = ac.calculate_rms(peak_voltage)

        self.assertAlmostEqual(rms, 70.7106781)

    # Test calculations for normal current
    def test_calculate_rms_current(self) -> None:
        peak_current = 8

        rms = ac.calculate_rms(peak_current)

        self.assertAlmostEqual(rms, 5.65685425)

    # Test calculations when peak_value = 0
    def test_calculate_rms_zero_peak_value(self) -> None:
        peak_value = 0

        rms = ac.calculate_rms(peak_value)

        self.assertAlmostEqual(rms, 0)

    # Test if ValueError is raised when peak_value is negative
    def test_calculate_rms_negative_peak_value(self) -> None:
        peak_value = -8

        with self.assertRaises(ValueError):
            ac.calculate_rms(peak_value)

    # Test if ValueError is raised when peak_value is NaN or inf
    def test_calculate_rms_invalid_peak_value(self) -> None:
        peak_value1 = float("nan")
        peak_value2 = float("inf")
        peak_value3 = float("-inf")

        with self.assertRaises(ValueError):
            ac.calculate_rms(peak_value1)
        with self.assertRaises(ValueError):
            ac.calculate_rms(peak_value2)
        with self.assertRaises(ValueError):
            ac.calculate_rms(peak_value3)

# Test calculate period function
class TestCalculatePeriod(unittest.TestCase):
    # Test calculations for normal circumstances (result: terminating decimal)
    def test_calculate_period_terminating(self) -> None:
        frequency = 50

        period = ac.calculate_period(frequency)

        self.assertAlmostEqual(period, 0.02)

    # Test calculations for normal circumstances (result: repeating decimal)
    def test_calculate_period_repeating(self) -> None:
        frequency = 60

        period = ac.calculate_period(frequency)

        self.assertAlmostEqual(period, 1/60)

    # Test calculations for very low frequencies
    def test_calculate_period_low_frequency(self) -> None:
        frequency = 0.5

        period = ac.calculate_period(frequency)

        self.assertAlmostEqual(period, 2)

    # Test calculations for very high frequencies
    def test_calculate_period_high_frequency(self) -> None:
        frequency = 1000000

        period = ac.calculate_period(frequency)

        self.assertAlmostEqual(period, 1/1000000)

    # Test if ValueError is raised when frequency = 0
    def test_calculate_period_zero_frequency(self) -> None:
        frequency = 0

        with self.assertRaises(ValueError):
            ac.calculate_period(frequency)

    # Test if ValueError is raised when frequency is negative
    def test_calculate_period_negative_frequency(self) -> None:
        frequency = -60

        with self.assertRaises(ValueError):
            ac.calculate_period(frequency)

    # Test if ValueError is raised when frequency is NaN or inf
    def test_calculate_period_invalid_frequency(self) -> None:
        frequency1 = float("nan")
        frequency2 = float("inf")
        frequency3 = float("-inf")

        with self.assertRaises(ValueError):
            ac.calculate_period(frequency1)
        with self.assertRaises(ValueError):
            ac.calculate_period(frequency2)
        with self.assertRaises(ValueError):
            ac.calculate_period(frequency3)

# Test AC waveform generation function
class TestGenerateACWaveform(unittest.TestCase):
    # Test if the number of points is correct
    def test_generate_ac_waveform_number_of_points(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = 100

        times, voltages = ac.generate_ac_waveform(peak_voltage, frequency, points)

        self.assertEqual(len(times), points)
        self.assertEqual(len(voltages), points)

    # Test calculations of beginning and end points
    def test_generate_ac_waveform_beginning_and_end(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = 5

        times, voltages = ac.generate_ac_waveform(peak_voltage, frequency, points)

        self.assertAlmostEqual(times[0], 0)
        self.assertAlmostEqual(times[-1], 0.02)

        self.assertAlmostEqual(voltages[0], 0)
        self.assertAlmostEqual(voltages[-1], 0)

    # Test calculations for quarter-cycle peak
    def test_generate_ac_waveform_quarter_cycle_peak(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = 5

        _, voltages = ac.generate_ac_waveform(peak_voltage, frequency, points)

        self.assertAlmostEqual(voltages[1], 10)

    # Test if ValueError is raised when peak_voltage = 0
    def test_generate_ac_waveform_zero_peak_voltage(self) -> None:
        peak_voltage = 0
        frequency = 50
        points = 5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test if ValueError is raised when peak_voltage is negative
    def test_generate_ac_waveform_negative_peak_voltage(self) -> None:
        peak_voltage = -10
        frequency = 50
        points = 5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test if ValueError is raised when peak_voltage is NaN or inf
    def test_generate_ac_waveform_invalid_peak_voltage(self) -> None:
        peak_voltage1 = float("nan")
        peak_voltage2 = float("inf")
        peak_voltage3 = float("-inf")

        frequency = 50
        points = 5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage1, frequency, points)
        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage2, frequency, points)
        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage3, frequency, points)

    # Test if ValueError is raised when frequency = 0
    def test_generate_ac_waveform_zero_frequency(self) -> None:
        peak_voltage = 10
        frequency = 0
        points = 5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test if ValueError is raised when frequency is negative
    def test_generate_ac_waveform_negative_frequency(self) -> None:
        peak_voltage = 10
        frequency = -50
        points = 5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test if ValueError is raised when frequency is NaN or inf
    def test_generate_ac_waveform_invalid_frequency(self) -> None:
        peak_voltage = 10

        frequency1 = float("nan")
        frequency2 = float("inf")
        frequency3 = float("-inf")

        points = 5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency1, points)
        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency2, points)
        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency3, points)

    # Test if ValueError is raised when points = 0
    def test_generate_ac_waveform_zero_points(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = 0

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test if ValueError is raised when points = 1
    def test_generate_ac_waveform_one_point(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = 1

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test calculations for 2 points (minimum number of points)
    def test_generate_ac_waveform_two_points(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = 2

        times, _ = ac.generate_ac_waveform(peak_voltage, frequency, points)

        self.assertAlmostEqual(times[0], 0)
        self.assertAlmostEqual(times[-1], 0.02)

    # Test if ValueError is raised when points is a float (decimal)
    def test_generate_ac_waveform_float_points(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = 2.5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test if ValueError is raised when points is a boolean (True/False)
    def test_generate_ac_waveform_boolean_points(self) -> None:
        peak_voltage = 10
        frequency = 50
        points1 = True
        points2 = False

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points1)
        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points2)

    # Test if ValueError is raised when points is negative
    def test_generate_ac_waveform_negative_points(self) -> None:
        peak_voltage = 10
        frequency = 50
        points = -5

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points)

    # Test if ValueError is raised when points is NaN or inf
    def test_generate_ac_waveform_invalid_points(self) -> None:
        peak_voltage = 10
        frequency = 50

        points1 = float("nan")
        points2 = float("inf")
        points3 = float("-inf")

        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points1)
        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points2)
        with self.assertRaises(ValueError):
            ac.generate_ac_waveform(peak_voltage, frequency, points3)
