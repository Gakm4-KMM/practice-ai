import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file in the working directory with optional command-line arguments. The function returns the output (STDOUT and STDERR) of the file. The run stops after 30 seconds.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of command-line arguments to give to the Python file",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args:
            command.extend(args)

        completed = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        if completed.returncode:
            return f"Process exited with code {completed.returncode}"
        if not completed.stderr and not completed.stdout:
            return f"No output produced"

        output_string = ""

        if completed.stdout:
            output_string += f"STDOUT: {completed.stdout}"
        if completed.stderr:
            output_string += f"STDERR: {completed.stderr}"

        return output_string

    except Exception as error:
        return f"Error: executing Python file: {error}"
