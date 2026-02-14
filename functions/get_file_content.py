import os
from config import MAX_CHARS
from google import genai
from google.genai import types

def get_file_content(working_directory, file_path):

    path_work_dir = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(path_work_dir, file_path))
    valid_target_dir = os.path.commonpath([path_work_dir, target_file]) == path_work_dir

    if valid_target_dir == False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isfile(target_file) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"' 
    

    try:

        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)

        # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

            return file_content_string

    except Exception as e:
        exception_str = str(e)
        return f"    Error: {exception_str}"
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads up to {MAX_CHARS} characters from file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to read from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"],
    ),
    
)