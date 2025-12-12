import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified python file, constrained to files within the working directory (including nested sub-directories).",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the python file relative to the working directory.",
            ),
              "args": types.Schema(
                  type=types.Type.ARRAY,
                  items=types.Schema(type=types.Type.STRING),
                  description="Optional: list of command line arguments to be passed to the python script."
              ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:
        working_directory = os.path.abspath(working_directory)
        path = os.path.join(working_directory, file_path)
        path = os.path.abspath(path)

        cmd = ["uv", "run", f'{path}'] + args

        #print(f'Path: {path}')
        #print(f'Working dir: {working_directory}')
        #print(f'cmd: {cmd}')

        if not path.startswith(working_directory):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(path):
            return f'Error: File "{file_path}" not found.'
        if not path.lower().endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        proc = subprocess.run(cmd, timeout=30, cwd=working_directory, capture_output=True, text=True)
        output = ""
        output += "STDOUT:" + proc.stdout
        if proc.stderr != None and proc.stderr != "":
            output += "\nSTDERR:" + proc.stderr
        if proc.returncode != 0:
            output += f"\nProcess exited with code {proc.returncode}"
        
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    