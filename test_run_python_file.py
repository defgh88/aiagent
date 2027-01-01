from functions.run_python_file import run_python_file


def test() -> None:
    result = run_python_file("calculator", "main.py")
    print(f"\n{result}")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f"\n{result}")

    result = run_python_file("calculator", "tests.py")
    print(f"\n{result}")

    result = run_python_file("calculator", "../main.py")
    print(f"\n{result}")

    result = run_python_file("calculator", "nonexistent.py")
    print(f"\n{result}")

    result = run_python_file("calculator", "lorem.txt")
    print(f"\n{result}")


if __name__ == "__main__":
    test()
