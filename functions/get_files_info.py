import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs_path, directory))

        if os.path.commonpath([working_dir_abs_path, target_dir]) != working_dir_abs_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'



        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f'Error: {e}'
