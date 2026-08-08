from array import array
import tkinter as tk

def create_btn(row, col):
    btn = tk.Button(grid_frame, text="", font=("Arial", 40), width=5, height=2,
                    relief="flat", bg="white", fg="black", activebackground="white",
                    command=lambda r=row, c=col: make_move(r, c))
    btn.grid(row=row, column=col, padx=2, pady=2)
    return btn

def update_btn(row, col, player):
    btn = buttons[row][col]
    symbol = "X" if player == 1 else "O"
    btn.config(text=symbol, fg="black")

def create_board():
    board = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]
    return board

def make_move(row, col):
    global player
    if board[row][col] == 0:
        board[row][col] = player
        update_btn(row, col, player)
        print(print_board(board))
        if check_winner(board) == True:
            label2.config(text=f"Le joueur {player} a gagné !", fg="green")
            for i in range(3):
                for j in range(3):
                    buttons[i][j].config(state="disabled")
            return True
        elif check_draw(board) == True:
            label2.config(text="Match nul !", fg="blue")
            return True
        else:
            if player == 1:
                player = 2
            else:
                player = 1
            label2.config(text=f"C'est au tour du joueur {player}.", fg="black")
    else:
        label2.config(text="Case déjà occupée ! Veuillez choisir une autre case.", fg="red")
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

def reset_game():
    global player, board
    board = create_board()
    player = 1
    label2.config(text="Le joueur 1 est X et le joueur 2 est O.", fg="black")
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text="", state="normal", fg="black")

    
#main program

window = tk.Tk()
window.title("Tic Tac Toe")
window.geometry("900x800")

label = tk.Label(window, text="Bienvenue dans le jeu du X/O !", font=("Arial", 20))
label.pack(pady=20)

label2 = tk.Label(window, text="Le joueur 1 est X et le joueur 2 est O.", font=("Arial", 16))
label2.pack(pady=40)

grid_frame = tk.Frame(window, bg="black")
grid_frame.pack()

reset_button = tk.Button(window, text="Recommencer", font=("Arial", 16), command=reset_game)
reset_button.pack(pady=20)

board = create_board()
player = 1

buttons = [[None for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        buttons[i][j] = create_btn(i, j)    

window.mainloop()