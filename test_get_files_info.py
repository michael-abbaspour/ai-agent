from functions.get_files_info import get_files_info

def test():
    current_dir = get_files_info("calculator", ".") 
    pkg_dir = get_files_info("calculator", "pkg")
    bin_dir = get_files_info("calculator", "/bin")
    parent_dir = get_files_info("calculator", "../")

    print("Results for current directory:")
    print(current_dir)

    print("Result for 'pkg' directory:\n")
    print(pkg_dir)

    print("Result for '/bin' directory:\n")
    print(bin_dir)

    print("Result for '../' directory:\n")
    print(parent_dir)

if __name__ == "__main__":
    test()
