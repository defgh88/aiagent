import os
import subprocess


def run_python_file(
    working_directory: str, rel_file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_directory = os.path.abspath(working_directory)
        file_path = os.path.normpath(os.path.join(working_directory, rel_file_path))
        if os.path.commonpath([working_directory, file_path]) != working_directory:
            return f'Error: Cannot execute "{rel_file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path):
            return f'Error: "{rel_file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{rel_file_path}" is not a Python file'
        command = ["python", file_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(
            command, cwd=working_directory, capture_output=True, text=True, timeout=30
        )
        output_str = ""
        if completed_process.returncode:
            output_str += f"Process exited with code {completed_process.returncode}"
        if not completed_process.stdout and not completed_process.stderr:
            output_str += "No output produced"
        else:
            output_str += f"STDOUT: {completed_process.stdout}"
            output_str += f"STDERR: {completed_process.stderr}"
        return output_str
    except Exception as e:  # noqa: BLE001 - tool boundary; errors are reported back to the LLM
        return f"Error: executing Python file: {e}"
