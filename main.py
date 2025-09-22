import random
import os

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
end_game = False
while not end_game:
    start_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")


    def add():
        integer = 0
        for number in list_2:
            integer += number
        return integer


    def add_2():
        integer_1 = 0
        for that in list_1:
            integer_1 += that
        return integer_1


    if start_game == 'y':
        os.system('clear' if os.name == 'posix' else 'cls')
        from art import logo

        print(logo)
        your_cards = random.randint(0, 12)
        y_c = random.randint(0, 12)
        cards_1 = cards[your_cards]
        cards_2 = cards[y_c]
        computer = random.randint(0, 12)
        computer_cards = cards[computer]
        list_1 = [computer_cards]
        list_2 = [cards_1, cards_2]

        print(f"  Your cards: {list_2}, current score: {add()} ")
        print(f"  Computer's first card: {computer_cards}")
        previous_number = 0
        while previous_number < 21:
            cont = input("Type 'y' to get another card, type 'n' to pass: ")
            if cont == 'y':
                list_2.append(cards[random.randint(0, 12)])

                if add() > 21:
                    if 11 in list_2:
                        list_2.remove(11)
                        list_2.append(1)

                print(f"  Your cards: {list_2}, current score: {add()} ")

                if add() > 21:
                    while add_2() < 17:
                        something = random.randint(0, 12)
                        list_1.append(cards[something])
                    print(f"  Computer's final hand: {list_1}, final score: {add_2()}")

                    if add() > 21:
                        print("You lose")
                        previous_number = 24
                    elif add_2() > 21:
                        print("You win")
                        previous_number = 27
                    elif add() > add_2():
                        print("You win")
                        previous_number = 25
                    elif add() == add_2():
                        print("Draw")
                        previous_number = 27

                    else:
                        print("You lose")
                        previous_number = 26
            else:
                while add_2() < 17:
                    something = random.randint(0, 12)
                    list_1.append(cards[something])
                print(f"Computer's final hand: {list_1}, final score: {add_2()}")
                if add() > 21:
                    print("You lose")
                    previous_number = 24
                elif add_2() > 21:
                    print("You win")
                    previous_number = 27
                elif add() > add_2():
                    print("You win")
                    previous_number = 25
                elif add() == add_2():
                    print("Draw")
                    previous_number = 27

                else:
                    print("You lose")
                    previous_number = 26
    else:
        end_game = True







