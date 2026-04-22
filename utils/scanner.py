import os

# Supported source files
valid_extensions = [
    ".py", ".js", ".java", ".cpp",
    ".c", ".ts", ".html", ".css"
]

# Folders to skip for speed
skip_folders = [
    "docs", "test", "tests",
    "venv", "__pycache__",
    "node_modules", ".git",
    "build", "dist",
    ".next", ".idea", ".vscode"
]

# Important filenames first
priority_names = [
    "app.py",
    "main.py",
    "server.py",
    "routes.py",
    "models.py",
    "views.py",
    "index.js",
    "api.js"
]

def scan_code_files(folder_path):
    code_files = []

    for root, dirs, files in os.walk(folder_path):

        # Skip heavy folders
        dirs[:] = [d for d in dirs if d.lower() not in skip_folders]

        for file in files:

            # Valid code files only
            if any(file.lower().endswith(ext) for ext in valid_extensions):

                full_path = os.path.join(root, file)

                # Skip very large files (>300 KB) for speed
                try:
                    if os.path.getsize(full_path) > 300000:
                        continue
                except:
                    continue

                code_files.append(full_path)

    # Priority sorting
    code_files.sort(
        key=lambda x: (
            0 if os.path.basename(x).lower() in priority_names else 1,
            len(x)
        )
    )

    # Return top useful files only for speed
    return code_files[:15]