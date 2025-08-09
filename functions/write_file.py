import os
from google.genai import types

def write_file(working_directory, file_path, content):
    full_file_path = os.path.join(working_directory, file_path)
    
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_dir = os.path.abspath(full_file_path)
    
    if not abs_full_dir.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        split_full_dir = full_file_path.split('/')
        trimmed = '/'.join(split_full_dir[:-1])
        if not os.path.exists(trimmed):
            os.makedirs(trimmed)
            print(trimmed)
        
        with open(full_file_path, 'w') as file:
            file.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as error:
        return f"Error: {error}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text to a specific file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the desired file to write, relative to the working directory. Can create file and/or directory if specified.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content being written to the file."
            )
        },
    ),

)