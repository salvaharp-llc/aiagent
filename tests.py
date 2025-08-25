from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content


def main():
    # directories = [".", "pkg", "/bin", "../"]
    # for dir in directories:
    #     print(f"Results for '{dir}' directory:")
    #     print(get_files_info("calculator", dir))
    #     print("")

    files = ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]
    for file in files:
        print(f"Results for '{file}' file:")
        print(get_file_content("calculator", file))
        print("")
    

if __name__ == "__main__":
    main()