import os

def find_file(filename):
    drives = ["C:\\", "D:\\", "E:\\"]

    for drive in drives:
        if os.path.exists(drive):
            for root, dirs, files in os.walk(drive):
                for file in files:
                    if filename.lower() in file.lower():
                        path = os.path.join(root, file)
                        os.startfile(path)
                        return f"Opening:\n{path}"

    return "File not found."