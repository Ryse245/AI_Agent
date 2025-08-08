import os
from config import MAX_CHARACTERS

def get_file_content(working_directory, file_path):
    full_file_path = os.path.join(working_directory, file_path)
    if not os.path.isfile(full_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_dir = os.path.abspath(full_file_path)
    
    if not abs_full_dir.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    try:
        with open(full_file_path, 'r') as file:
            file_content_string = file.read(MAX_CHARACTERS)
            if len(file.read()) > MAX_CHARACTERS:
                file_content_string += f'[...File "{file_path}" truncated at 10000 characters].'
            return file_content_string
    except Exception as e:
        return f"Error: {e}"