import os
import urllib.parse as up

def get_all_subdirectory_files(directory):
    dicLength = len(directory)
    file_paths = []
    file_names = []
    
    for root, _, files in os.walk(directory):
        for file in files:
            full_path = os.path.join(root, file)
            if not file.endswith('.py'):  # Exclude Python files
                relative_path = full_path[dicLength:]  # Get relative path
                file_paths.append(relative_path)
                file_names.append(file)  # Store the filename
    
    return file_paths, file_names

if __name__ == "__main__":
    directory = os.getcwd()  # Get current directory
    filePaths, fileNames = get_all_subdirectory_files(directory)

    optFormat = 'rsj:{"type":"media","resid":"http://192.168.1.233:2333%s","title":"%s"}'
    raw = [optFormat % (up.quote(filePaths[i]), fileNames[i]) for i in range(len(filePaths))]

    for i in range(len(raw)):
        print(raw[i].replace('%5C','/'))