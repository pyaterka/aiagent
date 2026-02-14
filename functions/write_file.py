import os
from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):

    path_work_dir = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(path_work_dir, file_path))
    valid_target_dir = os.path.commonpath([path_work_dir, target_file]) == path_work_dir

    if valid_target_dir == False:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file) == True:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    try:

        with open(target_file, "w") as f:
            f.write(content)

            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        exception_str = str(e)
        return f"Error: {exception_str}"
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to the file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write",
            ),
        },
        required=["file_path", "content"],
    ),    
)