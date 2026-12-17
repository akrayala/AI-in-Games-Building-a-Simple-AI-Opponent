from colorama import init,Fore,Style
import random

init(autorest = True)
def displayboard(board):
    print()
    def colored(cell):
        if cell == "X":
            return Fore.RED + cell + Style.RESET_ALL
        elif cell == "O":
            return Fore.RED + cell + Style.RESET_ALL
        else:
            return Fore.YELLOW + cell + Style.RESET_ALL
    print(" "  + colored(board[0])+"|" + colored(board[1])+"|"+ colored(board[2]))
    print(Fore.CYAN+"---+---+---"+ Style.RESET_ALL)
    print(" "  + colored(board[3])+"|" + colored(board[4])+"|"+ colored(board[5]))
    print(Fore.CYAN+"---+---+---"+ Style.RESET_ALL)
    print(" "  + colored(board[6])+"|" + colored(board[7])+"|"+ colored(board[8]))
def playerchoice():
    symbol = ""
    while symbol not in ["X","O"]:
        symbol = input(Fore.GREEN+"Do you want to be x or o"+Style.RESET_ALL).upper()
    if symbol == "X":
        return("X","O")
    else:
        return ("O","X")
def playermove(board,symbol):
    move = -1
    while move not in range(1,10) or not board[move - 1].isdigit():
        try:
            move = int(input("Enter your move(1-9)"))
            if move not in range(1,10) or not board[move - 1].isdigit():
                print("Invalid Move Please Try again")
        except ValueError:
            print("Please enter a numbe between 1 - 9")
    board[move-1] = symbol

