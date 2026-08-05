from array import array

def create_board():
    board = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]
    return board

def make_move(board, row, col, player):
    if board[row][col] == 0:
        board[row][col] = player
        return True
    else:
        print("mouvement invalide ! Case déjà occupée.")
        return False

def check_winner(board):
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] == board[1][i] == board[2][i] != 0:
            return True
    for j in range(3):
        if board[j][0] == board[j][1] == board[j][2] and board[j][0] == board[j][1] == board[j][2] != 0:
            return True
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] == board[1][1] == board[2][2] != 0:
        return True
    elif board[0][2] == board[1][1] == board[2][0] and board[0][2] == board[1][1] == board[2][0] != 0:
        return True  
   
    return False

def check_draw(board):
    if check_winner(board) == True:
        return False
    for row in board:
        if 0 in row:
            return False
    return True
def switch_player(player):
    if player == 1:
        return 2
    else:
        return 1
def print_board(board):
    for row in board:
        spot_a = row[0]
        spot_b = row[1]
        spot_c = row[2]

        if spot_a == 0:
            spot_a = " "
        elif spot_a == 1:
            spot_a = "X"
        else:
            spot_a = "O"

        if spot_b == 0:
            spot_b = " "
        elif spot_b == 1:
            spot_b = "X"
        else:
            spot_b = "O"
        
        if spot_c == 0:
            spot_c = " "
        elif spot_c == 1:
            spot_c = "X"
        else:
            spot_c = "O"
        print(spot_a + " | " + spot_b + " | " + spot_c)
        print("---------")
    
#main program

print("Bienvenue dans le jeu du X/O !")

while True:
    board = create_board()
    player = 1

    while True:
        print_board(board)
        print("Joueur", player, "à vous de jouer !")
        row = int(input("Entrez le numéro de la ligne (0-2) : "))
        col = int(input("Entrez le numéro de la colonne (0-2) : "))
        if make_move(board, row, col, player) == True:
            if check_winner(board):
                print_board(board)
                print("Félicitations ! Le joueur", player, "a gagné !")
                break
            elif check_draw(board):
                print_board(board)
                print("Match nul !")
                break
            player = switch_player(player)

    play_again = input("Voulez-vous rejouer ? (o/n) : ")
    if play_again != "o":
        print("Merci d'avoir joué !")
        break

