import sys

from json_parser import Parser


def tests():

    # Map each step to a list of (file_path, should_pass)
    TESTS = {
        "1": [
            ("./jsonparser/tests/step1/invalid.json", False),
            ("./jsonparser/tests/step1/valid.json", True),
        ],
        "2": [
            ("./jsonparser/tests/step2/invalid.json", False),
            ("./jsonparser/tests/step2/invalid2.json", False),
            ("./jsonparser/tests/step2/valid.json", True),
            ("./jsonparser/tests/step2/valid2.json", True),
        ],
        "3": [
            ("./jsonparser/tests/step3/invalid.json", False),
            ("./jsonparser/tests/step3/valid.json", True),
        ],
        "4": [
            ("./jsonparser/tests/step4/invalid.json", False),
            ("./jsonparser/tests/step4/valid.json", True),
            ("./jsonparser/tests/step4/valid2.json", True),
        ],
    }

    for step, tests in TESTS.items():
        print(f"JSON Parser Test: Step {step}: Running tests...")

        for file_path, should_pass in tests:
            print(f"JSON Parser Test: {file_path}: Testing...")

            try:
                Parser(file_path)

                if not should_pass:
                    print(
                        f"JSON Parser Test: {file_path}: should have failed but passed."
                    )
                    return False
            except SystemExit:
                if should_pass:
                    print(
                        f"JSON Parser Test: {file_path}: should have passed but failed."
                    )
                    return False

            print(f"JSON Parser Test: {file_path}: passed.")

    return True


if __name__ == "__main__":

    if tests():
        print("All tests passed.")

    else:
        sys.exit(1)
