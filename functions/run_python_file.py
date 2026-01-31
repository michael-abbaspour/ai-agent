import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        base_abs_path = os.path.abspath(working_directory)
        candidate_file_path = file_path if os.path.isabs(file_path) else os.path.join(base_abs_path,
                                                                                     file_path)
        candidate_normalize = os.path.normpath(candidate_file_path)
        candidate_abs_path = os.path.abspath(candidate_normalize)

        if os.path.commonpath([base_abs_path, candidate_abs_path]) != base_abs_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(candidate_abs_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not candidate_abs_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", candidate_abs_path]

        if args:
            command.extend(args)

        run_subprocess = subprocess.run(command, cwd=base_abs_path, capture_output=True,
                                        timeout=30,
                                        text=True,
                                        check=False)

        command_msg = [] 
        if run_subprocess.returncode != 0:
            command_msg.append(f"Process exited with code {run_subprocess.returncode}")
        if not run_subprocess.stdout and not run_subprocess.stderr:
            command_msg.append("No output produced")
        if run_subprocess.stdout:
            command_msg.append(f"STDOUT:\n{run_subprocess.stdout}")
        if run_subprocess.stderr:
            command_msg.append(f"STDERR:\n{run_subprocess.stderr}")

        return "\n".join(command_msg)
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file that is being written to. Must be within the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional number of arguments to provide when running the subprocess. Default is None",
                items=types.Schema(type=types.Type.STRING)
            )
        },
        required=["file_path"]
    )
) 
