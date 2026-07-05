import os
import sys

def traverse_dir():
    root_dir = None
    exclude_dir = None
    cmake_file = "CMakeLists.txt"
    if sys.argv[1]:
        root_dir = sys.argv[1]
    else:
        print("Specify root dir")
        exit(0)
    if sys.argv[2]:
        exclude_dir = sys.argv[2]
    print(f"Using root dir {root_dir}")
    print(f"Using file {cmake_file}")
    if os.path.isfile(cmake_file):
        print(f"File exists removing {cmake_file}")
        os.remove(cmake_file)
    with open(cmake_file, 'w') as f:
        f.write("cmake_minimum_required(VERSION 3.23)\n")
        f.write("project(project)\n")
        f.write("add_executeable(project)\n")
        f.write("target_sources(\nPRIVATE\n")
        for root, dirs, files in os.walk(root_dir, topdown=True):
            if exclude_dir not in root:
                for file in files:
                    if file.endswith(".c"):
                        print(f"Found file {file}")
                        f.write(os.path.join(root, file) + "\n")
        f.write(")")

if __name__ == '__main__':
    traverse_dir()
