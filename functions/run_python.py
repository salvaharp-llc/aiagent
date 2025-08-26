import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    full_path =os.path.abspath(os.path.join(working_directory, file_path))
    abs_cwd = os.path.abspath(working_directory)
    if not full_path.startswith(abs_cwd):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        command = ["python", file_path]
        if args:
            command.extend(args)

        result = subprocess.run(
            command, 
            capture_output=True, 
            timeout=30, 
            cwd=abs_cwd, 
            text=True
        )
        output = []
        if result.stdout:
            output.append(f'STDOUT:\n{result.stdout}')
        if result.stderr:
            output.append(f'STDERR: {result.stderr}')
        if result.returncode:
            output.append(f'Process exited with code {result.returncode}')
        return "\n".join(output) if output else "No output produced"
    except Exception as err:
        return f'Error: executing Python file: {err}'
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified python file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
             "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The arguments to run the specified file with. If not provided, runs the file with no arguments.",
            ),
        },
    ),
)