import os

from google.genai import types
from config import MAX_CHARS_LIMIT


def get_file_content(working_directory, file_path):
    try:
        base_abs_path = os.path.abspath(working_directory)
        # Treat file_path as relative to `base_abs_path` unless it's absolute
        candidate_file_path = file_path if os.path.isabs(file_path) else os.path.join(base_abs_path, file_path)
        candidate_normalize = os.path.normpath(candidate_file_path)
        candidate_abs_path = os.path.abspath(candidate_normalize)

        if os.path.commonpath([base_abs_path, candidate_abs_path]) != base_abs_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(candidate_abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(candidate_abs_path, mode="r") as file:
            file_content_string = file.read(MAX_CHARS_LIMIT)
            msg = f'[...File "{file_path}" truncated at {MAX_CHARS_LIMIT} characters]'
            if file.read(1):
                file_content_string += msg 

        return file_content_string
    except Exception as e:
        return f"Error reading file contents: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file up to a maximum limit of characters. Truncates the content if this limit is exceeded",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file that is being written to. Must be within the working directory",
            )
        },
        required=["file_path"]
    )
) 
