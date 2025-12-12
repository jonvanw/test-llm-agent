import os
from google.genai import types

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

def get_files_info(working_directory, directory="."):
    try:
        working_directory = os.path.abspath(working_directory)
        path = os.path.join(working_directory, directory)
        path = os.path.abspath(path)
        # print(f"path: {path}")
        if not path.startswith(working_directory):
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(path):
            raise Exception(f'Error: "{directory}" is not a directory')
        files = os.listdir(path)
        dir_info = []
        for filename in files:
            file_path = os.path.join(path, filename)
            is_dir = os.path.isdir(file_path)
            size = os.path.getsize(file_path)
            file_info = f'- {filename}: file_size={size} bytes, is_dir={is_dir}'
            dir_info.append(file_info)
        return "\n".join(dir_info)
    except Exception as e:
        return f"Error: {e}"