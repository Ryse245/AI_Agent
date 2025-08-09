import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    
    full_file_path = os.path.join(working_directory, file_path)
    
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_dir = os.path.abspath(full_file_path)
    
    if not abs_full_dir.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(full_file_path):
        return f'Error: File "{file_path}" not found.'
    
    split_file = file_path.split('.')
    if split_file[-1] != "py":
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        command = ["python", full_file_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command, timeout=30, capture_output=True)
        if completed_process == None:
            return "No output produced"
        output = f"STDOUT:\n{completed_process.stdout.decode()}\nSTDERR:\n{completed_process.stderr.decode()}\n"
        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}\n"
        return output

    except Exception as error:
        return f"Error: executing Python file: {error}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file with given arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the desired Python file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument passed in to Python file."
                ),
                description="List of arguments passed to Python file."
            )
        },
    ),

)
    