# Generate CMake File python script
## Generates a CMakeLists.txt file in the current directory

### Usage
> $ python generate-cmake.py <root_dir> <exclude_directories> <extensions_to_use>

### Example
> $ cd <your_project_source>

> $ python generate-cmake.py . ".\build .\objs\lib" ".c .cpp .rc"

### Requirements
python 3 and above
