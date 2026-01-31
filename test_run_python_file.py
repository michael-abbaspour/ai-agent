
from functions.run_python_file import run_python_file


def test():
    test_calc_usage_instruct = run_python_file("calculator", "main.py") 
    test_calc_1 = run_python_file("calculator", "main.py", ["3 + 5"]) 
    test_calc_tests = run_python_file("calculator", "tests.py")
    test_calc_error_1 = run_python_file("calculator", "../main.py")
    test_calc_error_2 = run_python_file("calculator", "nonexistent.py")
    test_calc_error_3 = run_python_file("calculator", "lorem.txt")

    print(test_calc_usage_instruct)
    print(test_calc_1)
    print(test_calc_tests)
    print(test_calc_error_1)
    print(test_calc_error_2)
    print(test_calc_error_3)

if __name__ == "__main__":
    test()
