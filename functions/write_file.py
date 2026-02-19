import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target = os.path.commonpath([working_dir_abs, target]) == working_dir_abs

        if not valid_target:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target), exist_ok=True)


        with open(target, "w") as f:
            characters_written = f.write(content)
            return f'Successfully wrote to "{target}" ({characters_written} characters written)'

    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path the the file you want to write to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The contents to write to the file"
            ),
        },
        required=["file_path"]
    ),
)