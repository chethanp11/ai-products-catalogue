import os

def generate_documentation(file_path):
    return f"- Functionality of {file_path}"

def get_files_in_directory(directory):
    file_list = []
    for root, _, files in os.walk(directory):
        for file in files:
            file_list.append(os.path.join(root, file))
    return file_list

def process_directory(directory):
    if not os.path.isdir(directory):
        return {"error": "Invalid directory path"}
    file_list = get_files_in_directory(directory)
    documentation = {}
    for file_path in file_list:
        try:
            documentation[file_path] = generate_documentation(file_path)
        except Exception as e:
            documentation[file_path] = str(e)
    return documentation