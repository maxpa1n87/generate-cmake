import os
import sys

def traverse_dir():
    root_dir = None
    exclude_dirs = None
    cmake_file = "CMakeLists.txt"
    extensions = ".c .cpp .rc"
    if len(sys.argv) >=2 and sys.argv[1]:
        root_dir = sys.argv[1]
    else:
        print("Specify root dir")
        exit(0)
    if len(sys.argv) >= 3 and sys.argv[2]:
        exclude_dirs = sys.argv[2].split()
        print(exclude_dirs)
    if len(sys.argv) >= 4 and sys.argv[3]:
        extensions = sys.argv[3].split()
        print(extensions)
    print(f"Using root dir {root_dir}")
    print(f"Using file {cmake_file}")
    if os.path.isfile(cmake_file):
        print(f"File exists removing {cmake_file}")
        os.remove(cmake_file)
    with open(cmake_file, 'w') as f:
        f.write("cmake_minimum_required(VERSION 3.23)\n")
        f.write("project(project)\n")
        f.write("add_executable(project)\n")
        f.write("target_sources(project" + "\n" + " " * 2 + "PRIVATE\n")
        for root, dirs, files in os.walk(root_dir):
            if any(dir in root for dir in exclude_dirs):
                continue
            else:
                for file in files:
                    if file.endswith(tuple(extensions)):
                        full_filename = os.path.join(root, file)
                        full_filename = full_filename.replace("\\", "/")
                        print(f"Found file {full_filename}")
                        f.write(" " * 4 + full_filename + "\n")
        f.write(")\n")

if __name__ == '__main__':
    traverse_dir()
