import os
from google.genai import types

def write_file(working_directory, file_path, content):
    full_path =os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    dirname = os.path.dirname(full_path)
    if not os.path.exists(dirname):
        try:
            os.makedirs(dirname)
        except Exception as err:
            return f"Error: creating directory: {err}"
    
    if os.path.exists(full_path) and os.path.isdir(full_path):
        return f'Error: "{file_path}" is a directory, not a file'

    try:
        with open(full_path, "w") as f:
            ch_written = f.write(content)
        return f'Successfully wrote to "{file_path}" ({ch_written} characters written)'
    except Exception as err:
        return f'Error: writing to file: {err}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites the contents of the specified file, the file is created if it does not exist, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write the contents in, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write in the specified file.",
            ),
        },
    ),
)