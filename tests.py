from functions.get_files_info import get_files_info


def main():
    directories = [".", "pkg", "/bin", "../"]
    for dir in directories:
        print(f"Results for '{dir}' directory:")
        print(get_files_info("calculator", dir))
        print("")


if __name__ == "__main__":
    main()