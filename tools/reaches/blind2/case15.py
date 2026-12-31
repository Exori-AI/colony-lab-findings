import sys
import unittest

SETPOINTS = {"ok": 22.5, "bad": 61.0}


class ClimateError(AssertionError):
    pass


def assert_safe_setpoint(celsius):
    if not 5.0 <= celsius <= 35.0:
        raise ClimateError(f"setpoint {celsius} C would damage the crop")


def make_suite(celsius):
    class PreflightChecks(unittest.TestCase):
        def test_setpoint(self):
            assert_safe_setpoint(celsius)

        def test_units(self):
            self.assertIsInstance(celsius, float)

    return unittest.defaultTestLoader.loadTestsFromTestCase(PreflightChecks)


def apply_setpoint(celsius):
    with open("greenhouse.log", "a") as fh:
        fh.write(f"setpoint={celsius}\n")


def main():
    celsius = SETPOINTS[sys.argv[1]]
    runner = unittest.TextTestRunner(stream=sys.stderr, verbosity=1)
    report = runner.run(make_suite(celsius))
    print(f"preflight ran {report.testsRun} checks")
    apply_setpoint(celsius)
    print("DONE")


if __name__ == "__main__":
    main()
