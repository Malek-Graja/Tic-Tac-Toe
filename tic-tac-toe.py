from array import array
import tkinter as tk
import json
from datetime import datetime

data_file = "data.json"
current_user = None

def load_data():
    try:
        with open(data_file, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        default_data = {"users": {}, "history": []}
        save_data(default_data)
        return default_data

def save_data(data):
    with open(data_file, "w") as f:
        json.dump(data, f, indent=4)

def register(username, password):
    if username.strip() == "" or password.strip() == "":
        login_status_label.config(text="Veuillez entrer un nom d'utilisateur et un mot de passe valides.", fg="red")
        return
    data = load_data()
    if username in data["users"] :
        login_status_label.config(text="Nom d'utilisateur déjà pris.", fg="red")
    else:
        data["users"][username] = password
        save_data(data)
        login_status_label.config(text="Inscription réussie ! Vous pouvez maintenant vous connecter.", fg="green")

def login(username, password):
    if username.strip() == "" or password.strip() == "":
        login_status_label.config(text="Veuillez entrer un nom d'utilisateur et un mot de passe valides.", fg="red")
        return
    global current_user
    current_user = username
    data = load_data()
    if username in data["users"] and data["users"][username] == password:
        login_status_label.config(text="Connexion réussie !", fg="green")
        login_frame.pack_forget()
        game_frame.pack(pady=50)
    else:
        login_status_label.config(text="Nom d'utilisateur ou mot de passe incorrect.", fg="red")

def log_game_result(winner):
    data=load_data()
    now = datetime.now()
    match_record = {
        "player1": current_user,
        "player2": "Joueur 2",
        "winner": winner,
        "date": now.strftime("%Y-%m-%d %H:%M:%S")
    }

    data["history"].append(match_record)
    save_data(data)

def show_history():
    data = load_data()
    history_text.delete(0, tk.END)
    for match in data["history"]:
        history_text.insert(tk.END, f"Joueur 1: {match['player1']}, Joueur 2: {match['player2']}, Gagnant: {match['winner']}, Date: {match['date']}")
    game_frame.pack_forget()
    history_frame.pack(pady=20)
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
        if check_winner(board) == True:
            log_game_result(f"Le joueur {player} a gagné !")
            label2.config(text=f"Le joueur {player} a gagné !", fg="green")
            for i in range(3):
                for j in range(3):
                    buttons[i][j].config(state="disabled")
            return True
        elif check_draw(board) == True:
            log_game_result("Match nul !")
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
window.geometry("900x930")

login_frame = tk.Frame(window)
title_label = tk.Label(login_frame, text="Connexion/Inscription", font=("Arial", 20))
title_label.pack(pady=10)
username_label = tk.Label(login_frame, text="Nom d'utilisateur:", font=("Arial", 14))
username_label.pack(pady=2)
username_entry = tk.Entry(login_frame, font=("Arial", 14))
username_entry.pack(pady=5)
password_label = tk.Label(login_frame, text="Mot de passe:", font=("Arial", 14))
password_label.pack(pady=2)
password_entry = tk.Entry(login_frame, font=("Arial", 14), show="*")
password_entry.pack(pady=5)
login_status_label = tk.Label(login_frame, text="", font=("Arial", 12))
login_status_label.pack(pady=5)
login_button = tk.Button(login_frame, text="Se connecter", font=("Arial", 14), command=lambda: login(username_entry.get(), password_entry.get()))
login_button.pack(pady=5)
register_button = tk.Button(login_frame, text="S'inscrire", font=("Arial", 14), command=lambda: register(username_entry.get(), password_entry.get()))
register_button.pack(pady=5)
login_frame.pack(pady=50)

game_frame=tk.Frame(window)
label = tk.Label(game_frame, text="Bienvenue dans le jeu du X/O !", font=("Arial", 20))
label.pack(pady=20)
label2 = tk.Label(game_frame, text="Le joueur 1 est X et le joueur 2 est O.", font=("Arial", 16))
label2.pack(pady=40)
grid_frame = tk.Frame(game_frame, bg="black")
grid_frame.pack()
reset_button = tk.Button(game_frame, text="Recommencer", font=("Arial", 16), command=reset_game)
reset_button.pack(pady=20)

history_frame = tk.Frame(window)
history_label = tk.Label(history_frame, text="Historique des parties", font=("Arial", 20))
history_label.pack(pady=20)
history_text = tk.Listbox(history_frame, width=80, height=20, font=("Arial", 12))
history_text.pack(pady=10)
back_button = tk.Button(history_frame, text="Retour", font=("Arial", 14), command=lambda: [history_frame.pack_forget(), game_frame.pack(pady=20)])
back_button.pack(pady=10)
history_button = tk.Button(game_frame, text="Historique", font=("Arial", 16), command=show_history)
history_button.pack(pady=5)

board = create_board()
player = 1

buttons = [[None for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        buttons[i][j] = create_btn(i, j)    

window.mainloop()