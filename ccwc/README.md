# CCWC (Coding Challenge Word Count)

## A from scratch Python recreation of the Unix `wc` utility supporting newline, word, byte, character, and max line-length counts.

This project is a Python-based recreation of the Unix `wc` (word count) command-line utility. It allows users to analyse files or standard input by counting newline, words, bytes, and characters, as well as identifying the length of the longest line. Users can specify which measurements they want through command-line flags, process multiple files at once, and receive neatly formatted results directly in the terminal.

## Features

- newline, word, byte, and character counting
- Longest line identification
- Multiple file processing
- Standard input and pipe support
- Combined totals
- Command-line option handling

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/Kirat-D/coding-challenges.git
```

2. **Navigate to the project directory**

```bash
cd "coding-challenges/ccwc"
```

3. **Run the program**

```bash
python ccwc.py [options] [files...]
```

## Usage
CCWC supports several command-line options, allowing you to choose which information to retrieve.

### Available options

| Option | Description |
| --- | --- |
| `-l` | Count the number of newline characters (`\n`)|
| `-w` | Count the number of words |
| `-c` | Count the number of bytes |
| `-m` | Count the number of characters |
| `-L` | Count the length of the longest line |

if no options are specified, CCWC defaults to counting newline, words, and bytes (`-lwc`)  
The `-c` and `-m` options are mutually exclusive. If both are specified, the last option takes precedence.

### Examples

#### Count newline, words, and bytes (default):

```bash
python ccwc.py test.txt
```

#### Count newline only:

```bash
python ccwc.py -l test.txt
```

#### Count words and bytes:

```bash
python ccwc.py -wc test.txt
```

#### Count characters:

```bash
python ccwc.py -m test.txt
```

#### Find the longest line:

```bash
python ccwc.py -L test.txt
```

#### Process multiple files:

```bash
python ccwc.py file1.txt file2.txt
```

#### Read using a pipe:

```bash
cat test.txt | python ccwc.py
```

#### Read input:

```bash
python ccwc.py
```

Press `Ctrl + D` (Linux/macOS) or `Ctrl + Z`, then `Enter` (Windows) to end input.

#### Combine multiple options:

```bash
python ccwc.py -lwcmL test.txt
```

### Notes

- Multiple options can be combined into a single argument.
- Multiple files can be processed at once.
- When multiple files are successfully processed, a combined total is displayed.
- Use `--` to indicate the end of options, allowing filenames beginning with `-` to be processed.

```bash
python ccwc.py -- -filename.txt
```

## License

Distributed under the MIT License. See `LICENSE.txt` for more information.

## Acknowledgements

- [Coding Challenges](https://codingchallenges.fyi)