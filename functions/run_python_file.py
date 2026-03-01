import os
import subprocess
from google.genai import types

#                   "calculator",       "main.py", ["3 + 5"]
def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir,file_path))
        if os.path.commonpath([abs_working_dir,abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]
        if args:
            command.extend(args)
        process = subprocess.run(command,capture_output=True,cwd=abs_working_dir,text=True,timeout=30)
        final = ""
        if process.returncode != 0:
            final = f"Process exited with code {process.returncode}"
        if not process.stdout and not process.stderr:
            final += "No output produced"
        if process.stdout:
            final += f"STDOUT:{process.stdout}"
        if process.stderr:
            final += f"STDERR: {process.stderr}"
            #final += f"STDOUT:{process.stdout} STDERR:{process.stderr}"
        return final
        #
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs the file_path specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path path to file to exsecute, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"],
    ),
)
