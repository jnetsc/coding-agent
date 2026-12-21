from functions.run_python_file import run_python_file

def test() -> None:
    result = run_python_file("calculator", "main.py")
    print("Result for main.py")
    print(f"{result}\n")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result for current 'main.py, 3 + 5'")
    print(f"{result}\n")

    result = run_python_file("calculator", "tests.py")
    print("Result for 'tests.py'")
    print(f"{result}\n")

    result = run_python_file("calculator", "../main.py")
    print("Result for '../main.py':")
    print(f"{result}\n")

    result = run_python_file("calculator", "nonexistent.py")
    print("Result for 'nonexistent.py':")
    print(f"{result}\n")

    result = run_python_file("calculator", "lorem.txt")
    print("Result for 'nonexistent.py':")
    print(f"{result}\n")

if __name__ == "__main__":
    test()
