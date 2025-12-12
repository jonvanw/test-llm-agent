from functions.write_file import write_file

result = write_file("calculator", "not-lorem.txt", "wait, this isn't lorem ipsum")
print('Result for "not-lorem.txt":')
print(result)
print()

result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print()
print('Result for "morelorem.txt":')
print(result)
print()

result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print()
print('Result for "temp.txt":')
print(result)
print()