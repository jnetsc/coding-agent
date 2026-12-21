import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)

        result = subprocess.run(command, cwd=abs_working_dir, timeout=30, capture_output=True, text=True, check=True)

        subprocess_output = ""

        if result.returncode != 0:
            subprocess_output += f"Process exited with code {result.returncode}\n"
        if result.stderr == None and result.stdout == None:
            subprocess_output += "No output produced\n"
        else: subprocess_output += f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}"

        return subprocess_output

    except Exception as e:
        return f"Error: executing Python file: {e}"
