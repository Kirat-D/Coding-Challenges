import locale
import sys


class CCWC:

    def __init__(self, arguments):
        
        file_names, files_contents, options, errors = self.parse(arguments)

        results, total_result, self.width = self.process(file_names, files_contents, options, errors)

        self.output(file_names, results, total_result, errors)

    # Parse the arguments into options and files
    def parse(self, arguments):

        end_of_options = False
        options = ''
        file_names = []
        files_contents = []
        errors = {}

        for arg in arguments[1:]:
            # Check if the argument is an option
            if arg.startswith('-') and not end_of_options:

                # Get input if '-' is provided as an argument
                if arg == '-':
                    files_contents.append(sys.stdin.buffer.read())
                    file_names.append('-')

                else:
                    # -- is the end of options marker
                    if arg == '--':
                        end_of_options = True

                    # Check if it is a valid option
                    elif all(char in 'clmwL' for char in arg[1:]):
                        for flag in arg[1:]:
                            if flag not in options:

                                # Can only have one of 'c' or 'm' in the option string
                                if flag in ('c', 'm'):
                                    options = options.replace('c', '').replace('m', '')
                                
                                options += flag

                    else:
                        print(f"ccwc: unrecognized option '{arg}'", file=sys.stderr)
                        sys.exit(1)

            # Otherwise interpret as a file
            else:
                try:
                    # Store the file information
                    with open(arg, 'rb') as f:
                        files_contents.append(f.read())
                        file_names.append(arg)

                except OSError as e:
                    # Format the error message
                    errors[len(files_contents)] = (f"ccwc: {e.filename}: {e.strerror}")

                    files_contents.append(b'')
                    file_names.append(arg)

        # Set default options
        if not options:
            options = 'lwc'

        # Get input when no input files are provided
        if not files_contents:
            files_contents.append(sys.stdin.buffer.read())
            file_names.append('')

        return file_names, files_contents, options, errors

    # Get information about content
    def info(self, options, content):

        information = []
        encoding = locale.getencoding()

        if 'l' in options:
            information.append(content.count(b'\n'))

        if 'w' in options:
            word_split = content.split()

            information.append(len(word_split))

        if 'c' in options:
            information.append(len(content))

        # Character count using the system's locale encoding
        if 'm' in options:
            decoded = content.decode(encoding, errors='replace')

            information.append(len(decoded))

        if 'L' in options:
            lines = content.split(b'\n')
            longest_line = 0

            # Record longest decoded line length
            for line in lines:
                decoded_line = line.decode(encoding, errors='replace')

                longest_line = max(longest_line, len(decoded_line))

            information.append(longest_line)

        return information

    # Turn file information into individual information lines
    def process(self, file_names, files_contents, options, errors):
        
        results = {}
        width = []
        
        # Start recording total if multiple files are being processed
        successful_files = len(file_names) - len(errors)
        total_result = [] if successful_files > 1 else None

        # Process each file
        for file in range(len(file_names)):

            # If file was opened successfully
            if not errors.get(file):
                results[file] = self.info(options, files_contents[file])

                # If total result not recorded
                if total_result is None:
                    # Update column widths to fit the largest value
                    if width:
                        for flag in range(len(width)):
                            width[flag] = max(width[flag], len(str(results[file][flag])))

                    # Initialize column widths from the first result
                    else:
                        for flag in range(len(results[file])):
                            width.append(len(str(results[file][flag])))

                else:
                    if total_result:
                        for index, values in enumerate(zip(total_result, results[file])):
                            is_longest_line = 'L' in options and index == len(total_result) - 1

                            # Use the maximum for longest line counts; sum others
                            if is_longest_line:
                                total_result[index] = max(values)
                            else:
                                total_result[index] = sum(values)

                        # Update column widths for new totals
                        for flag in range(len(total_result)):
                            width[flag] = len(str(total_result[flag]))

                    # Initialize total and column widths using first successful file
                    else:
                        total_result = results[file]

                        for flag in range(len(total_result)):
                            width.append(len(str(total_result[flag])))

        return results, total_result, width

    # Standardizes the output format for each line of information
    def format_output(self, value, label):
        formatted_nums = " ".join(f"{str(val): >{w}}" for val, w in zip(value, self.width))
        return f"{formatted_nums} {label}"

    # Prints the output
    def output(self, file_names, results, total_result, errors):
        for row in range(len(file_names)):

            if errors.get(row):
                print(errors[row], file=sys.stderr)
            else:
                print(self.format_output(results[row], file_names[row]))

        # Print the total line if needed
        if total_result:
            print(self.format_output(total_result, 'total'))
    
if __name__ == "__main__":
    CCWC(sys.argv)