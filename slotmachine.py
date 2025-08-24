import random


MAX_LINES = 3
MAX_BET = 1000
MIN_BET = 1
def deposit():
    while True:
        try:
            amount = float(input("Enter the amount to deposit: "))
            if amount > 0:
                break
            else:
                print("Deposit amount must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    return amount

def get_numbers_line():
    while True:
        try:
            lines = int(input(f"Enter the number of lines to bet on (1-{MAX_LINES}): "))
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print(f"Enter a valid number of lines (1-{MAX_LINES}).")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    return lines

def get_bet():
    while True:
        try:
            bet = float(input("Enter your bet amount: "))
            if bet > 0:
                break
            else:
                print(f"Bet amount must between {MIN_BET} and {MAX_BET} .")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    return bet


def main():
    balance = deposit()
    lines = get_numbers_line()
    while True:
        bet = get_bet()
        if bet <= balance:
            break
        else:
            print(f"Bet amount must between {MIN_BET} and {MAX_BET} .")
    total_bet = bet * lines
    print(f"You are betting {bet} on {lines} lines. Total bet amount: {total_bet}")



main()