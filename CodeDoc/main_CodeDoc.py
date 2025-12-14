import os
import yaml

PORTS_YAML_PATH = 'ports.yaml'

def review_code(path: str) -> dict:
    if not os.path.exists(path) or not os.path.isdir(path):
        return {"error": "Invalid or inaccessible path"}
    result = {}
    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                with open(file_path, 'r', encoding='utf-8') as f:
                    code = f.read()
                result[file_path] = document_functionality(code)
    return result

def document_functionality(code: str) -> str:
    summary = []
    lines = code.splitlines()
    for line in lines:
        if line.strip().startswith('def '):
            summary.append(f"Function: {line.strip()}")
        elif line.strip().startswith('class '):
            summary.append(f"Class: {line.strip()}")
    return "\n".join(summary)

def read_ports():
    with open(PORTS_YAML_PATH, 'r') as file:
        ports = yaml.safe_load(file)
    return ports