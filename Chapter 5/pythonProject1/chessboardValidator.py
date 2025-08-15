##chess dictionary validator

chessboard = {
            '8a': 'brook', '8b': 'bknight', '8c': 'bbishop', '8d': 'bqueen', '8e': 'bking', '8f': 'bbishop', '8g': 'bknight', '8h': 'brook',
            '7a': 'bpawn', '7b': 'bpawn', '7c': 'bpawn', '7d': 'bpawn', '7e': 'bpawn', '7f': 'bpawn', '7g': 'bpawn','7h': 'bpawn',
            '6a': ' ', '6b': ' ', '6c': ' ', '6d': ' ', '6e': ' ', '6f': ' ', '6g': ' ', '6h': ' ',
            '5a': ' ', '5b': ' ', '5c': ' ', '5d': ' ', '5e': ' ', '5f': ' ', '5g': ' ', '5h': ' ',
            '4a': ' ', '4b': ' ', '4c': ' ', '4d': ' ', '4e': ' ', '4f': ' ', '4g': ' ', '4h': ' ',
            '3a': ' ', '3b': ' ', '3c': ' ', '3d': ' ', '3e': ' ', '3f': ' ', '3g': ' ', '3h': ' ',
            '2a': 'wpawn', '2b': 'wpawn', '2c': 'wpawn', '2d': 'wpawn', '2e': 'wpawn', '2f': 'wpawn', '2g': 'wpawn', '2h': 'wpawn',
            '1a': 'wrook', '1b': 'wknight', '1c': 'wbishop', '1d': 'wqueen', '1e': 'wking', '1f': 'wbishop', '1g': 'wknight', '1h': 'wrook',
              }


def isValidChessBoard(board):
    # now that I have a way to check the each element in the dictionary, i need to take account to see if tehere are 16 bs and 16 ws
    bcount = 0
    wcount = 0
    for cell, piece in board.items():  #how would i iterate throught the dictionary board?
        #this line will check the 8th and 7th row values
        if cell.startswith('8') or cell.startswith('7'):
            #this part of the program is checking to see if the piece exists and if the first character is not b
            if piece and piece[0] == 'b':
                bcount+=1


            if piece and piece[0] != 'b':
                print('Invalid Board')
                return
        if cell.startswith('2') or cell.startswith('1'):

            if piece and piece[0] == 'w':
                wcount +=1


            if piece and piece[0] != 'w':
                print('Invalid Board')
                return

    print(str(bcount) +' '+str(wcount))


isValidChessBoard(chessboard)
