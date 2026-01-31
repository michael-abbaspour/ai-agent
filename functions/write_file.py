import os

from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        base_abs_path = os.path.abspath(working_directory)
        candidate_file_path = file_path if os.path.isabs(file_path) else os.path.join(base_abs_path,
                                                                                      file_path) 
        normalize_candidate_path = os.path.normpath(candidate_file_path)
        candidate_abs_path = os.path.abspath(normalize_candidate_path)
        
        if os.path.commonpath([base_abs_path, candidate_abs_path]) != base_abs_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(candidate_abs_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(candidate_abs_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        with open(candidate_abs_path, mode="w") as file:
            written_content = file.write(content)

        return f'Successfully wrote to "{file_path}" ({written_content} characters written)'

    except Exception as e:
        return f"Error writing file(s): {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file that is being written to. Must be within the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that is being written, or overwritten, to the file"
            )
        },
        required=["file_path", "content"]
    )
) 
