filename = 'data_1.txt'
with open(filename, 'r') as data_file:
    data = data_file.read().splitlines()
    
for i in range(len(data)):
    data[i] = int(data[i])

#num_rows = data.pop(0)
#num_columns = data.pop(0)

num_rows, num_columns = data[0:2]
del data[0:2]

print(num_rows, num_columns, data)

# counter (i)
i = 0
grid = []
for row_index in range(num_rows):
    row = []
    for column_index in range(num_columns):
        row.append(data[i])
        i += 1
    grid.append(row)
    
print(grid)