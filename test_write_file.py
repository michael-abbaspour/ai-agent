
from functions import write_file


def test():
    first_test = write_file.write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    second_test = write_file.write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    third_test = write_file.write_file("calculator", "/tmp/temp.txt", "this should not be allowed")

    print(first_test)
    print(second_test)
    print(third_test)

if __name__ == "__main__":
    test()
