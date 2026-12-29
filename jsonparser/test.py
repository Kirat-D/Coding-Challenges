import sys

from jsonparser.json_parser import Parser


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
        "5": [
            ("./jsonparser/tests/step5/fail1.json", False),
            ("./jsonparser/tests/step5/fail2.json", False),
            ("./jsonparser/tests/step5/fail3.json", False),
            ("./jsonparser/tests/step5/fail4.json", False),
            ("./jsonparser/tests/step5/fail5.json", False),
            ("./jsonparser/tests/step5/fail6.json", False),
            ("./jsonparser/tests/step5/fail7.json", False),
            ("./jsonparser/tests/step5/fail8.json", False),
            ("./jsonparser/tests/step5/fail9.json", False),
            ("./jsonparser/tests/step5/fail10.json", False),
            ("./jsonparser/tests/step5/fail11.json", False),
            ("./jsonparser/tests/step5/fail12.json", False),
            ("./jsonparser/tests/step5/fail13.json", False),
            ("./jsonparser/tests/step5/fail14.json", False),
            ("./jsonparser/tests/step5/fail15.json", False),
            ("./jsonparser/tests/step5/fail16.json", False),
            ("./jsonparser/tests/step5/fail17.json", False),
            ("./jsonparser/tests/step5/fail18.json", False),
            ("./jsonparser/tests/step5/fail19.json", False),
            ("./jsonparser/tests/step5/fail20.json", False),
            ("./jsonparser/tests/step5/fail21.json", False),
            ("./jsonparser/tests/step5/fail22.json", False),
            ("./jsonparser/tests/step5/fail23.json", False),
            ("./jsonparser/tests/step5/fail24.json", False),
            ("./jsonparser/tests/step5/fail25.json", False),
            ("./jsonparser/tests/step5/fail26.json", False),
            ("./jsonparser/tests/step5/fail27.json", False),
            ("./jsonparser/tests/step5/fail28.json", False),
            ("./jsonparser/tests/step5/fail29.json", False),
            ("./jsonparser/tests/step5/fail30.json", False),
            ("./jsonparser/tests/step5/fail31.json", False),
            ("./jsonparser/tests/step5/fail32.json", False),
            ("./jsonparser/tests/step5/pass1.json", True),
            ("./jsonparser/tests/step5/pass2.json", True),
            ("./jsonparser/tests/step5/pass3.json", True),
            ("./jsonparser/tests/step5/pass4.json", True),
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
                        f"JSON Parser Test: {file_path}: should have failed but passed"
                    )
                    return False
            except SystemExit:
                if should_pass:
                    print(
                        f"JSON Parser Test: {file_path}: should have passed but failed"
                    )
                    return False

            print(f"JSON Parser Test: {file_path}: passed")

    return True


if __name__ == "__main__":

    if tests():
        print("All tests passed!")

    else:
        sys.exit(1)
