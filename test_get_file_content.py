from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
ends_with_truncate_message = result.endswith('[...File "lorem.txt" truncated at 10000 characters]')
print('Reesults for "lorem.txt"')
print(f'Length: {len(result)}')
print(f'Truncated message present: {ends_with_truncate_message}')
if len(result) > 200:
    print(result[:100])
    print("...")
    print(result[-100:])
else:
    print(result)
print()

result = get_file_content("calculator", "main.py")
print()
print('Result for "main.py:"')
print(result)
print()

result = get_file_content("calculator", "pkg/calculator.py")
print()
print('Result for "pkg/calculator.py":')
print(result)
print()

result = get_file_content("calculator", "/bin/cat")
print()
print('Result for "bin/cat":')
print(result)
print()

result = get_file_content("calculator", "pkg/does_not_exist.py")
print()
print('Result for "pkg/does_not_exist.py":')
print(result)
print()