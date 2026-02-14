import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
   path_work_dir = os.path.abspath(working_directory) 
   target_dir = os.path.normpath(os.path.join(path_work_dir, directory))

   valid_target_dir = os.path.commonpath([path_work_dir, target_dir]) == path_work_dir
   if valid_target_dir == False:
        return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'
   if os.path.isdir(target_dir) == False:
        return f'    Error: "{directory}" is not a directory'
   
   target_strings = []
   for item in os.listdir(target_dir):
      
        try:

            target_item = os.path.normpath(os.path.join(target_dir, item))
            file_name = item
            is_dir = os.path.isdir(target_item)
            file_size = os.path.getsize(target_item)
            target_string = f"  - {file_name}: file_size={file_size} bytes, is_dir={is_dir}"
            target_strings.append(target_string)
        except Exception as e:
            exception_str = str(e)
            return f"    Error: {exception_str}"
        target_string = '\n'.join(target_strings)
   return target_string

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)