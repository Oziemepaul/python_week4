def process_file():
    """
    Reads content from a user-specified file, modifies it, and
    writes the result to a new file. Includes error handling for file operations.
    """
    input_filename = input("Please enter the name of the file to read (e.g., input.txt): ")
    output_filename = "modified_output.txt"

    try:
        # File Read Challenge: Read the file
        with open(input_filename, 'r') as file:
            content = file.read()
            print(f"Successfully read from '{input_filename}'.")

        # Modify the content (simple example: convert to uppercase)
        modified_content = content.upper()

        # File Write Challenge: Write to a new file
        with open(output_filename, 'w') as file:
            file.write(modified_content)
            print(f"Successfully wrote modified content to '{output_filename}'.")

    # Error Handling Lab: Handle file-related errors
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found. Please check the filename and try again.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Call the function to run the program
if __name__ == "__main__":
    process_file()