import os
from google.genai import types

MAX_CHARS = 10000

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Returns the contents of the file truncated to {MAX_CHARS}, constrained to files within the working directory (including nested sub-directories).",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the fiie from the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        working_directory = os.path.abspath(working_directory)
        path = os.path.join(working_directory, file_path)
        path = os.path.abspath(path)
        # print(f"path: {path}")
        if not path.startswith(working_directory):
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(path):
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        
        
        with open(path, "r") as f:
            
            file_content_string = f.read(MAX_CHARS)

            next_char = f.read(1)
            if next_char is not None and next_char != '':
                file_content_string += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                
            return file_content_string
    except Exception as e:
        return f"Error: {e}"