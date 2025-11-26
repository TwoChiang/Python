filename = 'data_1.txt'
with open(filename, 'r') as data_file:
    data = [int(x) for x in data_file.read().splitlines()]

print(data)