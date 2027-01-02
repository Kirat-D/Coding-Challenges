import pickle
import sys


class Huffman:
    def __init__(self, arg, name=None):
        self.name = name if name else arg
        self.content = self.read_file(arg)
        self.frequencies = self.calculate_frequencies(self.content)
        self.tree = self.build_tree(self.frequencies)
        self.encoding = self.convert_tree(self.tree)
        self.encode_content(self.content, self.encoding, self.name, self.tree)

    # Read the file
    def read_file(self, file_name):
        try:
            with open(file_name, "rb") as f:
                file_content = f.read()
        except OSError as e:
            print(f"Huffman: {e.filename}: {e.strerror}", file=sys.stderr)
            sys.exit(1)

        if not file_content:
            print(f"Huffman: {file_name}: File is empty", file=sys.stderr)
            sys.exit(1)

        return file_content

    # Count the frequencies of each byte in the file content
    def calculate_frequencies(self, content):
        frequencies = {}

        for byte in content:
            if byte in frequencies:
                frequencies[byte] += 1
            else:
                frequencies[byte] = 1

        return frequencies

    def build_tree(self, frequencies):
        tree = []

        for byte, frequency in frequencies.items():
            tree.append((frequency, byte))

        for each in range(len(tree) - 1):
            left = min(tree, key=lambda frequency: frequency[0])
            tree.remove(left)

            right = min(tree, key=lambda frequency: frequency[0])
            tree.remove(right)

            tree.append((left[0] + right[0], left, right))

        return tree[0]

    def convert_branch(self, branch):
        if len(branch) == 3:
            left = self.convert_branch(branch[1])
            right = self.convert_branch(branch[2])

            if isinstance(left, dict):
                for char in left:
                    left[char] += "0"
            elif isinstance(left, int):
                left = {left: "0"}

            if isinstance(right, dict):
                for char in right:
                    right[char] += "1"
            elif isinstance(right, int):
                right = {right: "1"}

            return {**left, **right}

        else:
            return branch[1]

    def convert_tree(self, tree):
        if len(tree) == 3:
            array_tree = self.convert_branch(tree)
            for char in array_tree:
                array_tree[char] = array_tree[char][::-1]

            return array_tree
        else:
            return {tree[1]: "0"}

    def encode_content(self, content, encoding, file_name, tree):
        bits = "".join(encoding[char] for char in content)
        padding = -len(bits) % 8
        encoded_content = bytes([padding]) + int(bits + "0" * padding, 2).to_bytes(
            (len(bits) + padding) // 8, byteorder="big"
        )

        with open(f"{file_name}.bin", "wb") as f:
            pickle.dump(tree, f)
            f.write(bytes(encoded_content))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        file_name = input("Enter a file name or path to read from: ")
        huffman_file = Huffman(file_name)
    elif len(sys.argv) > 3:
        print(
            "Huffman: Too many arguments provided. Please provide only one path and file name.",
            file=sys.stderr,
        )
        sys.exit(1)
    else:
        huffman_file = Huffman(sys.argv[1:])
