my_name = 'JP'

planet = 'Venus'

file_name = f'hello_from_{my_name}.txt'

message = f'Hello, {planet}!\n'

print('My name is: ', my_name)
print('I am going to write this message to a file: ', message)

with open(file_name, 'w') as file:
    file.write(message)

