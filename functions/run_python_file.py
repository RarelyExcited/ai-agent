import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target = os.path.commonpath([working_dir_abs, target]) == working_dir_abs

        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python3", target]
        if not args == None:
            command.extend(args)

        process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output = ""
        if process.returncode != 0:
            output += f"Process exited with code {process.returncode}\n"

        if process.stdout == None or process.stderr == None:
            output += "No output produced"
        else:
            output += f"STDOUT: {process.stdout}\nSTDERR: {process.stderr}"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"