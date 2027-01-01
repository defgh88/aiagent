import os

from openai.types.chat import ChatCompletionToolUnionParam


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_directory = os.path.abspath(working_directory)
        file_path = os.path.normpath(os.path.join(working_directory, file_path))
        if os.path.commonpath([working_directory, file_path]) != working_directory:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w") as f:
            f.write(content)
        return f'Sucessfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:  # noqa: BLE001 - tool boundary; errors are reported back to the LLM
        return f"Error: {e}"


schema_write_file: ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write or overwrite file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of file to write",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
