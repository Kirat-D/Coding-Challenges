import sys


class Parser:

    def __init__(self, argument=""):
        file_name = self.parse_input(argument)
        file_content = self.open_file(file_name)
        file_tokens = self.lexer(file_content)

        self.check_files(file_name, file_tokens)

    def parse_input(self, argument):
        try:
            argument = str(argument)
        except ValueError:
            print(f"JSON Parser: Invalid file '{argument}'")
            sys.exit(1)

        if argument == "":
            file_name = input("Enter JSON file name: ")
        else:
            file_name = argument
        return file_name

    def open_file(self, file_name):
        try:
            with open(file_name, "r") as f:
                file_content = f.read()
        except OSError as e:
            print(f"JSON Parser: {e.filename}: {e.strerror}")
            sys.exit(1)

        return file_content

    def lexer(self, content):
        file_tokens = []

        while content:
            if content[0] in ("{", "[", "}", "]"):
                file_tokens.append(content[0])
                content = content[1:]
            else:
                content = content[1:]

        return file_tokens

    def check_roots(self, tokens, name):
        if tokens and tokens[0] in ("{", "["):
            brackets = [tokens[0]]
            open_brackets = 1
            tokens = tokens[1:]

            for token in tokens:
                if open_brackets == 0:
                    print(f"JSON Parser: {name}: Unexpected end of input")
                    return False
                elif token in ("{", "["):
                    open_brackets += 1
                    brackets.append(token)
                elif token in ("}", "]"):
                    open_brackets -= 1

                    if not brackets:
                        print(
                            f"JSON Parser: {name}: Unexpected closing delimiter '{token}'"
                        )
                        return False

                    last_bracket = brackets.pop()

                    if (last_bracket == "{" and token != "}") or (
                        last_bracket == "[" and token != "]"
                    ):
                        print(
                            f"JSON Parser: {name}: Unexpected closing delimiter '{token}', expected '{last_bracket}'"
                        )
                        return False

            if open_brackets > 0:
                print(f"JSON Parser: {name}: Expecting '{brackets[-1]}' to close")
                return False

        else:
            print(f"JSON Parser: {name}: JSON must start with '{{' or '['")
            return False

        return True

    def check_files(self, name, tokens):
        checks = [self.check_roots(tokens, name)]

        if all(checks):
            print(f"JSON Parser: {name}: File is valid JSON.")
        else:
            sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(
            f"JSON Parser: Expected 1 argument (JSON file), but got {len(sys.argv) - 1}."
        )
        sys.exit(1)
    elif len(sys.argv) == 2:
        Parser(sys.argv[1])
    else:
        Parser()
