from functions.run_python_file import run_python_file

result = run_python_file("calculator", "main.py")
print('Result from running "calculator/main.py":')
print(result)
print()

result = run_python_file("calculator", "main.py", ["3 + 5"])
print()
print('Result from running ""calculator/main.py "3 + 5""":')
print(result)
print()

result = run_python_file("calculator", "tests.py")
print()
print('Result from running "calculator/tests.py":')
print(result)
print()

result = run_python_file("calculator", "../main.py")
print()
print('Result from running "./main.py":')
print(result)
print()

result = run_python_file("calculator", "nonexistent.py")
print()
print('Result from running "calculator/nonexistent.py":')
print(result)
print()

result = run_python_file("calculator", "lorem.txt")
print()
print('Result from running "calculator/lorem.txt":')
print(result)
print()