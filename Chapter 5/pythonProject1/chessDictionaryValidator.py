chessboard = {
    '8a': 'brook',  '8b': 'bknight',  '8c': 'bbishop',  '8d': 'bqueen',  '8e': 'bking',  '8f': 'bbishop',  '8g': 'bknight', '8h': 'brook',
    '7a': 'bpawn',  '7b': 'bpawn',  '7c': 'bpawn',  '7d': 'bpawn',  '7e': 'bpawn',  '7f': 'bpawn',  '7g': 'bpawn',  '7h': 'bpawn',
    '6a': ' ',  '6b': ' ',  '6c': ' ',  '6d': ' ',  '6e': ' ',  '6f': ' ',  '6g': ' ',  '6h': ' ',
    '5a': ' ',  '5b': ' ',  '5c': 'b ',  '5d': ' ',  '5e': ' ',  '5f': ' ',  '5g': ' ',  '5h': ' ',
    '4a': ' ',  '4b': ' ',  '4c': ' ',  '4d': ' ',  '4e': ' ',  '4f': ' ',  '4g': ' ',  '4h': ' ',
    '3a': ' ',  '3b': ' ',  '3c': ' ',  '3d': ' ',  '3e': ' ',  '3f': ' ',  '3g': ' ',  '3h': ' ',
    '2a': 'wpawn',  '2b': 'wpawn ',  '2c': 'wpawn ',  '2d': 'wpawn',  '2e': 'wpawn',  '2f': 'wpawn',  '2g': 'wpawn',  '2h': 'wpawn',
    '1a': 'wrook ',  '1b': 'wknight',  '1c': 'wbishop',  '1d': 'wqueen',  '1e': 'wking',  '1f': 'wbishop',  '1g': 'wknight',  '1h': 'wrook',
}

def isValidChessBoard(board):
    whitePiecesCount = 0
    blackPiecesCount = 0
    # i need a way to check specifically for the necessary pieces for each player(brook, wrook, bking, wking, etc.)

    #I created these two player lists to validate if eachpiece can be found in the dictionary
    #I could create a list for each player and specify all the starting pieces each player should have
    #this section will go through each piece of the dictionary and them to their corresponding player
    blackPlayerPieces = {'brook', 'brook', 'bknight', 'bknight', 'bbishop', 'bbishop', 'bqueen', 'bking',
                         'bpawn',  'bpawn',  'bpawn',  'bpawn',  'bpawn',  'bpawn',  'bpawn', 'bpawn'}

    whitePlayerPieces = {'wrook', 'wrook', 'wknight', 'wknight', 'wbishop', 'wbishop', 'wqueen', 'wking',
                         'wpawn',  'wpawn',  'wpawn',  'wpawn',  'wpawn',  'wpawn',  'wpawn', 'wpawn'}

    if all(item not in board.values() for item in blackPlayerPieces):
        print('Invalid Board')
        return 'False'

    if all(item not in board.values() for item in whitePlayerPieces):
        print('invalid')
        return print('False')



    for cell, piece in board.items():


        if piece[0] == 'b':
            blackPiecesCount += 1
        elif piece[0] == 'w':
            whitePiecesCount += 1


        if blackPiecesCount > 16 or whitePiecesCount > 16:
            return print('False')

    print('True')

isValidChessBoard(chessboard)
