import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    full_path =os.path.abspath(os.path.join(working_directory, directory))

    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    try:
        names = os.listdir(full_path)
        return "\n".join(map(lambda name: 
                             f"- {name}: file_size={os.path.getsize(os.path.join(full_path, name))} bytes, is_dir={os.path.isdir(os.path.join(full_path, name))}"
                             , names))
    except Exception as err:
        return f"Error: {err}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)