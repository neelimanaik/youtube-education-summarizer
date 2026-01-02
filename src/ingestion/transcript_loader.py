

def load_transcript(file_path: str) -> str:
    """
    Load and print the content of a transcript file.

    Args:
        file_path (str): The path to the transcript file.
    """

    # Open the file in read mode ('r')
    with open(file_path, "r") as file:
        content = file.read() # read() method reads the entire file content
        print("File content:")
        print(content)
    return content