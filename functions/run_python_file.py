import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

    try:

        path_work_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(path_work_dir, file_path))
        valid_target_dir = os.path.commonpath([path_work_dir, target_file]) == path_work_dir

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        
        if args is not None: 
            command.extend(args)
     
    
        response = subprocess.run(command, capture_output=True, text=True, cwd=path_work_dir, timeout=30)

        output = []
        if response.returncode != 0:
            output.append(f"Process exited with code {response.returncode}")

        if not response.stdout and not response.stderr:
            output.append("No output produced")
        else:
            if response.stdout:
                output.append(f"STDOUT:\n{response.stdout}")
            if response.stderr:
                output.append(f"STDERR:\n{response.stderr}")
        
        return "\n".join(output)
    
    except Exception as e:
        
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to file to run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                    items=types.Schema(
                        type=types.Type.STRING,
                    ),
                description="Additional arguments",
            ),
        },
        required=["file_path"],
    ),    
)
