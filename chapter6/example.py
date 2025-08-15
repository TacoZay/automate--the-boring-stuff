#table printer
tableData = [['apples', 'oranges','cherries', 'banana'],
             ['Alice', 'Bob', 'Carol', 'David'],
             ['dogs', 'cats', 'moose', 'goose']]

def printTable(tableData):
    col_widths = [0] *len(tableData)

    for i in range(len(tableData)):
        col_widths[i] = max(len(item) for item in tableData[i])

    for row in zip(*tableData):
        for i, item in enumerate(row):
            print(item.rjust(col_widths[i]), end=' ')
        print()
    
printTable(tableData)