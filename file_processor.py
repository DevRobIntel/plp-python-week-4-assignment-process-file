def process_file(filename):
    try:
        # Try to open and read the file
        with open(filename, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return
    except IOError:
        print(f"Error: The file '{filename}' cannot be read.")
        return

    # Modify content - convert to uppercase
    modified_content = content.upper()

    # Create output filename
    output_filename = f"modified_{filename}"

    try:
        # Write the modified content to new file
        with open(output_filename, 'w') as file:
            file.write(modified_content)
        print(f"Success! Modified file saved as '{output_filename}'.")
    except IOError:
        print(f"Error: Unable to write to '{output_filename}'.")

def main():
    filename = input("Enter the filename to read: ")
    process_file(filename)

if __name__ == "__main__":
    main()
