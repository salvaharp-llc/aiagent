import os
from google.genai import types
from config import FILE_LENGTH_LIMIT

def get_file_content(working_directory, file_path):
    full_path =os.path.abspath(os.path.join(working_directory, file_path))

    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(full_path, "r") as f:
            file_content = f.read(FILE_LENGTH_LIMIT)
        if os.path.getsize(full_path) > FILE_LENGTH_LIMIT:
            file_content += f'[...File "{file_path}" truncated at {FILE_LENGTH_LIMIT} characters]'
        return file_content
    except Exception as err:
        return f'Error: {err}'
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Returns the content of the specified file, truncated if it goes over {FILE_LENGTH_LIMIT} characters , constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read the contents of, relative to the working directory.",
            ),
        },
    ),
)