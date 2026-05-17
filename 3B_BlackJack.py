import random

def dealcard():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card=random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) >21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)


def compare(u_score, c_score):
    if u_score == c_score:
        return "draw"

    elif c_score == 0:
        return "lose Opponent has black Jack"
    elif u_score == 0:
        return "you win with black Jack"
    elif u_score > 21:
        return "you lose over 21"
    elif c_score > 21:
        return "you win  opponent over 21"
    elif u_score > c_score:
        return "win"
    else:
        return "you lose"


def play_game():
    user_card = []
    computer_card = []
    computer_score = -1
    user_score = -1

    is_game_over = False

    for i in range(2):
        user_card.append(dealcard())
        computer_card.append(dealcard())

    while not is_game_over:
        user_score = calculate_score(user_card)
        computer_score = calculate_score(computer_card)
        print(f"Your cards: {user_card}, current score: {user_score}")
        print(f"Computer's first card: {computer_card[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal=input("Press any 'Y' to get another card and 'N' to pass")
            if user_should_deal=="Y":
                user_card.append(dealcard())
            else:
                is_game_over = True

    while computer_score != 0 or computer_score > 17:
        computer_card.append(dealcard())
        computer_score = calculate_score(computer_card)


    print(compare(user_score, computer_score))

while input("Do you want to play again? (Y/N) ").upper() != "Y":
    print("\n"*20)
    play_game()