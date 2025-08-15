tableData = [['apples', 'oranges','cherries', 'banana'],
             ['Alice', 'Bob', 'Carol', 'David'],
             ['dogs', 'cats', 'moose', 'goose']]


def printTable(tableData):

    col_widths = [0] * len(tableData)
    #Step 1: find the longest string in each column
    for i in range(len(tableData)):
        col_widths[i] = max(len(item) for item in tableData[i])

    #Step 2: Transpose and print rows with alignment
    for row in zip(*tableData):
        for i, item in enumerate(row):
            print(item.rjust(col_widths[i]), end=' ')
        print()





printTable(tableData)



