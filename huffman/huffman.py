import sys


class Huffman:
    def __init__(self, arg):
        self.content = self.read_file(arg)
        self.frequency = self.calculate_frequency(self.content)

    # Read the file
    def read_file(self, file_name):
        try:
            with open(file_name, "rb") as f:
                file_content = f.read()
        except OSError as e:
            print(f"JSON Parser: {e.filename}: {e.strerror}", file=sys.stderr)
            sys.exit(1)

        return file_content

    # Count the frequency of each byte in the file content
    def calculate_frequency(self, content):
        frequency = {}

        for byte in content:
            if byte in frequency:
                frequency[byte] += 1
            else:
                frequency[byte] = 1

        sorted_frequency = {}

        for byte in sorted(frequency, key=frequency.get, reverse=True):
            sorted_frequency[byte] = frequency[byte]

        return sorted_frequency


if __name__ == "__main__":
    if len(sys.argv) < 2:
        file_name = input("Enter a file name or path to read from: ")
        huffman_file = Huffman(file_name)
    elif len(sys.argv) > 2:
        print(
            "Huffman: Too many arguments provided. Please provide only one file name or path.",
            file=sys.stderr,
        )
        sys.exit(1)
    else:
        huffman_file = Huffman(sys.argv[1])
