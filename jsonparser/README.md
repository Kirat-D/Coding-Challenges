# JSON Parser - A JSON Validator

## Validate JSON files with a custom-built Python parser that checks syntax, identifies errors, and ensures your data follows the JSON specification.

This project is a from scratch implementation of a JSON parser written in Python. It reads JSON files, tokenizes their contents, and validates their syntax against the JSON specification. The parser identifies invalid structures, mismatched brackets, unterminated strings, invalid Unicode escapes, and other syntax errors, providing meaningful feedback to help users identify and understand problems in their JSON files.

## Getting Started

### Prerequisites

- Python 3.6 or later
- A JSON file to validate

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/Kirat-D/coding-challenges.git
```

2. **Navigate to the project directory**

```bash
cd "coding-challenges/jsonparser"
```

## Usage

Run the parser from your terminal using Python:

```bash
python json_parser.py
```

If prompted, enter the path of the JSON file you want to validate

## Example

Given a JSON file named `example.json`:

```json
{
  "name": "John",
  "age": 22,
  "is_student": true,
  "courses": ["Math", "Computer Science"]
}
```

The parser checks the file's syntax and reports whether the JSON is valid or identifies the errors preventing it from being parsed.

## Error Handling

The parser identifies common JSON syntax errors, including:

- Missing or unexpected commas and colons.
- Unclosed strings.
- Mismatched or unexpected brackets and braces.
- Invalid JSON values and data types.
- Invalid escape sequences and Unicode characters.
- Unexpected characters and trailing content.

**Note:** This project focuses on JSON syntax validation rather than modifying or formatting JSON files.

## License

Distributed under the MIT License. See `LICENSE.txt` for more information.

## Acknowledgements

- [Coding Challenges](https://codingchallenges.fyi)
