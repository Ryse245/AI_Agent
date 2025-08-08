import os

def get_files_info(working_directory, directory="."):
    full_directory = os.path.join(working_directory, directory)
    if not os.path.isdir(full_directory):
        return f'Error: "{directory}" is not a directory'
    abs_working_dir = os.path.abspath(working_directory)
    abs_full_dir = os.path.abspath(full_directory)
    if not abs_full_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    data = ""
    dir_list = os.listdir(full_directory)
    for item in dir_list:
        file_path = os.path.join(abs_full_dir, item)
        is_dir = os.path.isdir(file_path)
        file_size = os.path.getsize(file_path)
        data = data + f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
        if item != dir_list[-1]:
            data = data + "\n"
    
    return data