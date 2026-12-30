import sys


class Parser:

    def __init__(self, argument=""):
        self.file_name = self.get_name(argument)
        self.file_content = self.open_file(self.file_name)

        file_tokens = self.lexer(self.file_content)

        self.check_json(file_tokens)

    # Retrieve the JSON file name
    def get_name(self, argument):
        # If no argument is provided, prompt the user for a file name
        if argument == "":
            file_name = input("Enter JSON file name:\t")
        else:
            file_name = argument

        return file_name

    # Read the JSON file
    def open_file(self, file_name):
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                file_content = f.read()
        except OSError as e:
            print(f"JSON Parser: {e.filename}: {e.strerror}", file=sys.stderr)
            sys.exit(1)
        except UnicodeDecodeError:
            print(
                f"JSON Parser: {file_name}: File is not valid UTF-8 encoded text",
                file=sys.stderr,
            )
            sys.exit(1)

        return file_content

    # Validate a JSON string and return the remaining content
    def trim_string(self, content):
        try:
            while True:
                previous_char = content[0]
                content = content[1:]

                if previous_char == "\\":
                    if content[0] in (
                        '"',
                        "\\",
                        "/",
                        "b",
                        "f",
                        "n",
                        "r",
                        "t",
                    ):
                        # Save escape character as e for the next iteration
                        content = "e" + content[1:]
                        continue
                    elif content[0] == "u":
                        if len(content) < 5:
                            print(
                                f"JSON Parser: {self.file_name}: Fewer than 4 hexadecimal digits in unicode escape sequence ({content})",
                                file=sys.stderr,
                            )
                            sys.exit(1)

                        for char in content[1:5]:
                            if char.upper() not in "0123456789ABCDEF":
                                print(
                                    f"JSON Parser: {self.file_name}: Non-hexadecimal characters '{content[0:5]}' in unicode escape sequence",
                                    file=sys.stderr,
                                )
                                sys.exit(1)

                        # Leave final hexadecimal digit for the next iteration
                        content = content[4:]

                    else:
                        print(
                            f"JSON Parser: {self.file_name}: Invalid escape sequence '\\{content[0]}'",
                            file=sys.stderr,
                        )
                        sys.exit(1)

                elif content[0] <= "\u001f":
                    print(
                        f"JSON Parser: {self.file_name}: Control character 'U+{ord(content[0]):04X}' in string",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                elif content[0] == '"':
                    content = content[1:]
                    break

            return content

        except (IndexError, ValueError):
            print(
                f"JSON Parser: {self.file_name}: Unterminated string",
                file=sys.stderr,
            )
            sys.exit(1)

    # Validate a JSON number and return the remaining content
    def trim_num(self, content):
        # Remove the optional negative sign
        if content[0] == "-":
            content = content[1:]

            if not content:
                print(
                    f"JSON Parser: {self.file_name}: Invalid negative number, expected digit but got end of input",
                    file=sys.stderr,
                )
                sys.exit(1)

        # Validate the integer component
        if content[0] not in "0123456789":
            print(
                f"JSON Parser: {self.file_name}: Invalid number, expected digit but got '{content[0]}'",
                file=sys.stderr,
            )
            sys.exit(1)
        elif content[0] == "0":
            content = content[1:]
        elif content[0] in "123456789":
            content = content[1:]
            while content and content[0] in "0123456789":
                content = content[1:]

        # Validate the fractional component
        if content and content[0] == ".":
            content = content[1:]

            if not content:
                print(
                    f"JSON Parser: {self.file_name}: Expected digit after decimal point but got end of input",
                    file=sys.stderr,
                )
                sys.exit(1)
            elif content[0] in "0123456789":
                while content and content[0] in "0123456789":
                    content = content[1:]
            else:
                print(
                    f"JSON Parser: {self.file_name}: Expected digit after decimal point but got '{content[0]}'",
                    file=sys.stderr,
                )
                sys.exit(1)

        # Validate the exponent component
        if content and content[0].upper() == "E":
            content = content[1:]
            if content and content[0] in "+-":
                content = content[1:]

            if not (content and content[0] in "0123456789"):
                print(
                    f"JSON Parser: {self.file_name}: Expected digit in exponent",
                    file=sys.stderr,
                )
                sys.exit(1)

            while content and content[0] in "0123456789":
                content = content[1:]

        return content

    # Remove leading whitespace characters from the content
    def trim_whitespace(self, content):
        while content and content[0] in (" ", "\n", "\r", "\t"):
            content = content[1:]

        return content

    # Tokenize the JSON file contents
    def lexer(self, content):
        file_tokens = []

        while content:
            if content[0] in ("{", "[", "}", "]", ":", ","):
                file_tokens.append(content[0])
                content = content[1:]
            elif content.startswith('"'):
                content = self.trim_string(content)
                file_tokens.append("string")
            elif content[0] == "-" or content[0] in "0123456789":
                content = self.trim_num(content)
                file_tokens.append("number")
            elif content.startswith("true"):
                content = content[4:]
                file_tokens.append("true")
            elif content.startswith("false"):
                content = content[5:]
                file_tokens.append("false")
            elif content.startswith("null"):
                content = content[4:]
                file_tokens.append("null")
            elif content[0] in (" ", "\n", "\r", "\t"):
                content = self.trim_whitespace(content)
            else:
                print(
                    f"JSON Parser: {self.file_name}: Unexpected character '{content[0]}'",
                    file=sys.stderr,
                )
                sys.exit(1)

        return file_tokens

    # Validate the JSON document's delimiters
    def check_delimiters(self, tokens):
        if tokens[0] in ("{", "["):
            delimiters = [tokens[0]]
            tokens = tokens[1:]

            for token in tokens:
                if len(delimiters) == 0:
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected end of input",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                elif token in ("{", "["):
                    delimiters.append(token)
                elif token in ("}", "]"):
                    opening_delimiter = delimiters.pop()

                    if opening_delimiter == "{" and token != "}":
                        print(
                            f"JSON Parser: {self.file_name}: Unexpected closing delimiter '{token}', expected '}}'",
                            file=sys.stderr,
                        )
                        sys.exit(1)

                    elif opening_delimiter == "[" and token != "]":
                        print(
                            f"JSON Parser: {self.file_name}: Unexpected closing delimiter '{token}', expected ']'",
                            file=sys.stderr,
                        )
                        sys.exit(1)

            if len(delimiters) > 0:
                print(
                    f"JSON Parser: {self.file_name}: Expecting '{delimiters[-1]}' to close",
                    file=sys.stderr,
                )
                sys.exit(1)

        elif tokens[0] in ("}", "]"):
            print(
                f"JSON Parser: {self.file_name}: Unexpected closing delimiter '{tokens[0]}'",
                file=sys.stderr,
            )
            sys.exit(1)

        elif len(tokens) > 1:
            print(
                f"JSON Parser: {self.file_name}: JSON can only contain one root element, but got '{len(tokens)}' elements",
                file=sys.stderr,
            )
            sys.exit(1)

        return True

    # Validate object's syntax
    def check_objects(self, tokens):
        # Track the parsed tokens to validate structure ("|" represents the start of an object)
        parsed_tokens = ["|"]
        tokens = tokens[1:]
        # Define the valid values (string, number, object, array, true, false, null)
        values = ("string", "number", "{", "[", "true", "false", "null")

        while tokens:
            if tokens[0] in values:
                if parsed_tokens[-1] not in ("|", "{", ":", ","):
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected '{tokens[0]}' in object",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                elif tokens[0] != "string" or parsed_tokens[-1] not in ("|", "{", ","):
                    print(
                        f"JSON Parser: {self.file_name}: Expected string for key in object but got '{tokens[0]}'",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                elif tokens[0] == "{":
                    tokens = self.check_objects(tokens)
                    parsed_tokens.append("{")
                elif tokens[0] == "[":
                    tokens = self.check_arr(tokens)
                    parsed_tokens.append("[")
                else:
                    parsed_tokens.append(tokens[0])
                    tokens = tokens[1:]

            elif tokens[0] == ":":
                if parsed_tokens[-1] != "string" or parsed_tokens[-2] not in (
                    "|",
                    "{",
                    ",",
                ):
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected ':' in object",
                        file=sys.stderr,
                    )
                    sys.exit(1)

                parsed_tokens.append(":")
                tokens = tokens[1:]
            elif tokens[0] == ",":
                if (
                    len(parsed_tokens) < 4
                    or parsed_tokens[-1] not in values
                    or parsed_tokens[-2] != ":"
                ):
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected ',' in object",
                        file=sys.stderr,
                    )
                    sys.exit(1)

                parsed_tokens.append(",")
                tokens = tokens[1:]
            elif tokens[0] == "}":
                if parsed_tokens[-1] in (",", ":"):
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected '{parsed_tokens[-1]}' before '}}' in object",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                elif len(parsed_tokens) > 1 and (
                    parsed_tokens[-1] not in values or parsed_tokens[-2] != ":"
                ):
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected '}}' in object",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                else:
                    tokens = tokens[1:]
                    break

            else:
                print(
                    f"JSON Parser: {self.file_name}: Unexpected token '{tokens[0]}' in object",
                    file=sys.stderr,
                )
                sys.exit(1)

        else:
            print(
                f"JSON Parser: {self.file_name}: Expecting '}}' to close object",
                file=sys.stderr,
            )
            sys.exit(1)

        return tokens

    # Validate array's syntax
    def check_arr(self, tokens):
        # Track the parsed tokens to validate structure ("|" represents the start of an array)
        parsed_tokens = ["|"]
        tokens = tokens[1:]
        # Define the valid values (string, number, object, array, true, false, null)
        values = ("string", "number", "{", "[", "true", "false", "null")

        while tokens:
            if tokens[0] in values:
                if parsed_tokens[-1] not in ("|", "[", ","):
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected value '{tokens[0]}' in array",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                elif tokens[0] == "{":
                    tokens = self.check_objects(tokens)
                    parsed_tokens.append("{")
                elif tokens[0] == "[":
                    tokens = self.check_arr(tokens)
                    parsed_tokens.append("[")
                else:
                    parsed_tokens.append(tokens[0])
                    tokens = tokens[1:]

            elif tokens[0] == ",":
                if parsed_tokens[-1] not in values or parsed_tokens[-1] == "|":
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected ',' in array",
                        file=sys.stderr,
                    )
                    sys.exit(1)

                parsed_tokens.append(",")
                tokens = tokens[1:]
            elif tokens[0] == "]":
                if parsed_tokens[-1] == ",":
                    print(
                        f"JSON Parser: {self.file_name}: Unexpected ',' before ']' in array",
                        file=sys.stderr,
                    )
                    sys.exit(1)
                else:
                    tokens = tokens[1:]
                    break
            else:
                print(
                    f"JSON Parser: {self.file_name}: Unexpected token '{tokens[0]}' in array",
                    file=sys.stderr,
                )
                sys.exit(1)

        else:
            print(
                f"JSON Parser: {self.file_name}: Expecting ']' to close array",
                file=sys.stderr,
            )
            sys.exit(1)

        return tokens

    # Validate the JSON document's syntax
    def check_json(self, tokens):
        if not tokens:
            print(
                f"JSON Parser: {self.file_name}: JSON file is empty",
                file=sys.stderr,
            )
            sys.exit(1)

        self.check_delimiters(tokens)

        if tokens[0] == "{":
            self.check_objects(tokens)
        elif tokens[0] == "[":
            self.check_arr(tokens)

        print(f"JSON Parser: {self.file_name}: File is valid JSON.")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(
            f"JSON Parser: Expected 1 argument (JSON file), but got {len(sys.argv) - 1}.",
            file=sys.stderr,
        )
        sys.exit(1)
    elif len(sys.argv) == 2:
        Parser(sys.argv[1])
    else:
        Parser()
