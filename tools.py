
from pathlib import Path

# Main workspace where AI can create projects
WORKSPACE = Path("generated_projects")

WORKSPACE.mkdir(exist_ok=True)


def create_folder(folder_name):
    folder_path = WORKSPACE / folder_name

    folder_path.mkdir(parents=True, exist_ok=True)

    return f"Folder created: {folder_path}"


def create_file(folder_name, file_name, content):
    folder_path = WORKSPACE / folder_name
    folder_path.mkdir(parents=True, exist_ok=True)

    file_path = folder_path / file_name

    # Prevent access outside the project folder
    if Path(file_name).name != file_name:
        return "Invalid file name"

    file_path.write_text(content, encoding="utf-8")

    return f"File created successfully: {file_path}"
