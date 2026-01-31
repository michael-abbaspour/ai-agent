from functions.get_file_content import get_file_content


def test():
    test_trunc = get_file_content("calculator", "lorem.txt")
    test_main_content = get_file_content("calculator", "main.py")
    test_calculator_content = get_file_content("calculator", "pkg/calculator.py")
    test_error_1_content = get_file_content("calculator", "/bin/cat")
    test_error_2_content = get_file_content("calculator", "pkg/does_not_exist.py")

    print(test_trunc)
    print(test_main_content)
    print(test_calculator_content)
    print(test_error_1_content)
    print(test_error_2_content)


  
if __name__ == "__main__":
    test()
