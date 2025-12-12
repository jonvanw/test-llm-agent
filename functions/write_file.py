import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the specified contents to the specified file, constrained to files within the working directory (including nested sub-directories).",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to be written to relative to the working directory. The file and any parent folders are created if they don't already exist.",
            ),
            "content": types.Schema(
                  type=types.Type.STRING,
                  description="The new contents for the file. This replaces the existing file contents of the file if any."
              ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        working_directory = os.path.abspath(working_directory)
        path = os.path.join(working_directory, file_path)
        path = os.path.abspath(path)

        print(f'Path: {path}')

        if not path.startswith(working_directory):
            raise Exception(f'Cannot write to "{file_path}" as it is outside the permitted working directory')
        
        dir_name = os.path.dirname(path)
        print(f'dir: {dir_name}')
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
        
        with open(path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"