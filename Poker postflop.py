heart_cards = ["Ah", "Kh", "Qh", "Jh", "Th", "9h", "8h", "7h", "6h", "5h", "4h", "3h", "2h"]
diamond_cards = ["Ad", "Kd", "Qd", "Jd", "Td", "9d", "8d", "7d", "6d", "5d", "4d", "3d", "2d"]
spade_cards = ["As", "Ks", "Qs", "Js", "Ts", "9s", "8s", "7s", "6s", "5s", "4s", "3s", "2s"]
club_cards = ["Ac", "Kc", "Qc", "Jc", "Tc", "9c", "8c", "7c", "6c", "5c", "4c", "3c", "2c"]
suit_set = [heart_cards, diamond_cards, spade_cards, club_cards]
empty_full_deck = [[None for _ in range(0,13)] for _ in range(0,4)]
Flag = False

cards = ["A", "K", "Q", "J", "T", "9", "8", "7", "6", "5", "4", "3", "2"]   #Array containing each card
cards_index_rankings = ["2", "3", "4", "5", "6", "7", "8", "9", "T", "J", "Q", "K", "A"]


hand1_points_won = 0
hand2_points_won = 0
tie = 0
result_counter = []

def input_full_deck(empty_full_deck, suit_set):
    for i in range(0,4):
        suit = suit_set[i]
        for j in range(0,13):
                empty_full_deck[i][j] = suit[j]
    return empty_full_deck

full_deck = input_full_deck(empty_full_deck, suit_set)
#print(full_deck)


def make_one_dimensional_deck():
    one_dimensional_deck = []
    for x in range (0,4):
        for y in range (0,13):
            suit = suit_set[x]
            one_dimensional_deck.append(suit[y])
    #print(one_dimensional_deck)
    return one_dimensional_deck

full_flat_deck = make_one_dimensional_deck()


def hand_vs_hand():
    hand1 = str(input("Enter the first hand, using the first letter as a capital to" \
                " denote ten to ace and numbers for the rest. Use the first letter" \
                " of the suit (lower case) after each card."))
    hand2 = str(input("Enter the second hand, using the first letter as a capital to" \
                " denote ten to ace and numbers for the rest. Use the first letter" \
                " of the suit (lower case) after each card."))
    
    
    card1 = str(hand1[0] + hand1[1])
    card2 = str(hand1[2] + hand1[3])
    card3 = str(hand2[0] + hand2[1])
    card4 = str(hand2[2] + hand2[3])
    

    cards_to_remove = {card1, card2, card3, card4}

    deck_without_hands = [
        card for card in full_flat_deck
        if card not in cards_to_remove]

    return(deck_without_hands, hand1, hand2)

hand_vs_hand_results = hand_vs_hand()
deck_without_hands = hand_vs_hand_results[0]
hand1 = hand_vs_hand_results[1]
hand2 = hand_vs_hand_results[2]

def remove_flop_cards_from_deck(card1, card2, card3):

    cards_to_remove = {card1, card2, card3}

    deck_without_flop_cards = [
        card for card in deck_without_hands
        if card not in cards_to_remove]

    return(deck_without_flop_cards)

def remove_turn_card_from_deck(turn_card):

    cards_to_remove = {turn_card}

    deck_without_turn_card = [
        card for card in deck_without_flop_cards
        if card not in cards_to_remove]

    return(deck_without_turn_card)


def flop():
     flop_card1 = str(input("Enter the first card on the flop, using the first letter as a capital to" \
                " denote ten to ace and numbers for the rest. Use the first letter" \
                " of the suit (lower case) after each card."))
     flop_card2 = str(input("Enter the second card on the flop, using the first letter as a capital to" \
                " denote ten to ace and numbers for the rest. Use the first letter" \
                " of the suit (lower case) after each card."))
     flop_card3 = str(input("Enter the third card on the flop, using the first letter as a capital to" \
                " denote ten to ace and numbers for the rest. Use the first letter" \
                " of the suit (lower case) after each card."))
     deck_without_flop_cards = remove_flop_cards_from_deck(flop_card1, flop_card2, flop_card3)
     return (deck_without_flop_cards, flop_card1, flop_card2, flop_card3)


def turn():
     turn_card = str(input("Enter the turn card, using the first letter as a capital to" \
                " denote ten to ace and numbers for the rest. Use the first letter" \
                " of the suit (lower case) after each card."))
     deck_without_turn_card = remove_turn_card_from_deck(turn_card)
     return (deck_without_turn_card, turn_card)



     
flop_list = flop()
deck_without_flop_cards = flop_list[0]
flop_card1 = flop_list[1]
flop_card2 = flop_list[2]
flop_card3 = flop_list[3]




def royal_flush_check(seven_cards):
    for x in range(0,7):
        card1 = seven_cards[x] 
        value1 = str(card1[0])
        suit1 = str(card1[1])
        if value1 == "A" and ("K" + suit1) in seven_cards and ("Q" + suit1) in seven_cards and ("J" + suit1) in seven_cards and ("T" + suit1) in seven_cards:
            royal_flush = True
        else:
            royal_flush = False
    return royal_flush


def straight_flush_check(seven_cards):
    count = 0
    n=0
    for x in range(0,6 - n):
        
        card1 =seven_cards[x] 
        value1 = str(card1[0])
        card2 = seven_cards[x+1] 
        value2 = str(card2[0])
        index1 = cards.index(value1)
        index2 = cards.index(value2)
        card1suit = str(card1[1])
        card2suit = str(card2[1])
        if index1 == index2:
            x = x+1
            n = n+1
            straight_flush = False
        elif index1 == index2 - 1 and card1suit == card2suit:
                count = count + 1
                if count == 4:
                    straight_flush = True
                    highest = seven_cards[x-3-n]
                    points_value = str(highest[0])
                    points = cards_index_rankings.index(points_value)
                    return(straight_flush, points)
                elif count == 3:
                    straight_flush = specific_straight_flush_check(seven_cards)
                    return(straight_flush[0], straight_flush[1])
                else:
                    points = False
                    straight_flush = False
        else:
            points = False
            straight_flush = False

    return(straight_flush, points)

def specific_straight_flush_check(seven_cards):
    straight_flush = False
    for x in range(0,7):
        card1 = seven_cards[x] 
        value1 = str(card1[0])
        suit1 = str(card1[1])
        if value1 == "A":
            if ("2" + suit1) in seven_cards and ("3" + suit1) in seven_cards and ("4" + suit1) in seven_cards and ("5" + suit1) in  seven_cards:
                straight_flush = True
                return (straight_flush, 4)
            else:
                points = False
                straight_flush = False
        else: 
            points = False
            straight_flush = False
    return(straight_flush, points)
        


def quads_check(seven_cards):
    count = 0
    quads = False
    points = False

    for x in range(0, 4):
        card1 = seven_cards[x]
        value1 = str(card1[0])
        card2 = seven_cards[x+1] 
        value2 = str(card2[0])
        card3 = seven_cards[x+2] 
        value3 = str(card3[0])
        card4 = seven_cards[x+3] 
        value4 = str(card4[0])
        if value1 == value2 == value3 == value4:
            if count == 0:
                quads = True
                kicker_card = seven_cards[4]
                kicker_value = str(kicker_card[0])
                kicker = cards_index_rankings.index(kicker_value)
                value = cards_index_rankings.index(value1)
                points = [value, kicker]
                return(quads, points)
            elif count >= 1:
                quads = True
                kicker_card = seven_cards[0]
                kicker_value = str(kicker_card[0])
                kicker = cards_index_rankings.index(kicker_value)
                value = cards_index_rankings.index(value1)
                points = [value, kicker]
                return(quads, points)
            else:
                quads = False
                points = False
        else:
            quads = False
            points = False
            count = count + 1
    return(quads, points)




def full_house_check(seven_cards):
    pair_stop_if = False
    trips_stop_if = False
    full_house = False
    points = False
    for x in range(0, 5):
        card1 = seven_cards[x]
        value1 = str(card1[0])
        card2 = seven_cards[x+1] 
        value2 = str(card2[0])
        card3 = seven_cards[x+2] 
        value3 = str(card3[0])
        if value1 == value2 == value3 and not trips_stop_if:
            trips_stop_if = True
            trips_value = value1
        elif value1 == value2 and not pair_stop_if and (not trips_stop_if or value1 != trips_value):
            pair_stop_if = True
            pair_value = value1
        if pair_stop_if and trips_stop_if:
            full_house = True
            points = [cards_index_rankings.index(trips_value), 
                      cards_index_rankings.index(pair_value)]
            return(full_house, points)

    return(full_house, points)
        


    
    

def flush_check(seven_cards):
    hearts = 0
    diamonds = 0
    spades = 0
    clubs = 0

    for x in range(0, 7):
        card = seven_cards[x]
        suit = str(card[1])
        flush = False
        if suit == "h":
            hearts = hearts + 1
        elif suit == "d":
            diamonds = diamonds + 1
        elif suit == "s":
            spades = spades + 1
        elif suit == "c":
            clubs = clubs + 1
    
    if hearts >=5 :
        flush = True
        heart_indices = [i for i, card in enumerate(seven_cards) if card[1] == "h"]
        heart_indices = heart_indices[:5]
        heart_values = [seven_cards[i][0] for i in heart_indices]
        points = [cards_index_rankings.index(v) for v in heart_values]
    elif diamonds >=5 :
        flush = True
        diamond_indices = [i for i, card in enumerate(seven_cards) if card[1] == "d"]
        diamond_indices = diamond_indices[:5]
        diamond_values = [seven_cards[i][0] for i in diamond_indices]
        points = [cards_index_rankings.index(v) for v in diamond_values]
    elif spades >=5 :
        flush = True
        spade_indices = [i for i, card in enumerate(seven_cards) if card[1] == "s"]
        spade_indices = spade_indices[:5]
        spade_values = [seven_cards[i][0] for i in spade_indices]
        points = [cards_index_rankings.index(v) for v in spade_values]
    elif clubs >=5 :
        flush = True
        club_indices = [i for i, card in enumerate(seven_cards) if card[1] == "c"]
        club_indices = club_indices[:5]
        club_values = [seven_cards[i][0] for i in club_indices]
        points = [cards_index_rankings.index(v) for v in club_values]
    else:
        flush = False
        points = False
    return (flush, points)





def straight_check(seven_cards):
    card_values = [card[0] for card in seven_cards]
    # Map to ascending indices and remove duplicates
    indices = sorted(set([cards_index_rankings.index(v) for v in card_values]))

    # Check for normal straight
    count = 0
    for i in range(len(indices) - 1):
        if indices[i] + 1 == indices[i + 1]:
            count += 1
            if count >= 4:
                highest_index = indices[i + 1]
                points = highest_index  # index in cards_index_rankings
                return True, points
        else:
            count = 0

    # Special case for A-2-3-4-5 straight
    if all(v in card_values for v in ["A", "2", "3", "4", "5"]):
        points = cards_index_rankings.index("5")
        return True, points

    return False, False

def straight_check(seven_cards):
    card_values = [card[0] for card in seven_cards]
    indices = sorted(set([cards.index(v) for v in card_values]))

    count = 0
    for i in range(len(indices) - 1):
        if indices[i] + 1 == indices[i + 1]:
            count += 1
            if count >= 4:
                highest_index = indices[i + 1]
                highest_card_value = cards[highest_index]
                points = cards_index_rankings.index(highest_card_value)
                return True, points
        else:
            count = 0

    # Special case for A-2-3-4-5 straight
    if all(v in card_values for v in ["A", "2", "3", "4", "5"]):
        points = cards_index_rankings.index("5")  # 5 is the highest in A-5 straight
        return True, points

    return False, False


def trips_check(seven_cards):
    count = 0
    points = []
    for x in range(0, 5):
        card1 = seven_cards[x]
        value1 = str(card1[0])
        card2 = seven_cards[x+1] 
        value2 = str(card2[0])
        card3 = seven_cards[x+2] 
        value3 = str(card3[0])
        if value1 == value2 == value3:
            trips = True
            if count > 1:
                kicker_card_1 = seven_cards[0]
                kicker_card_2 = seven_cards[1]
                kicker1 = str(kicker_card_1[0])
                kicker2 = str(kicker_card_2[0])
                points = [cards_index_rankings.index(value1), cards_index_rankings.index(kicker1), cards_index_rankings.index(kicker2)]
                return (trips, points)
            elif count == 1:
                kicker_card_1 = seven_cards[0]
                kicker_card_2 = seven_cards[4]
                kicker1 = str(kicker_card_1[0])
                kicker2 = str(kicker_card_2[0])
                points = [cards_index_rankings.index(value1), cards_index_rankings.index(kicker1), cards_index_rankings.index(kicker2)]
                return (trips, points)
            elif count == 0:
                kicker_card_1 = seven_cards[3]
                kicker_card_2 = seven_cards[4]
                kicker1 = str(kicker_card_1[0])
                kicker2 = str(kicker_card_2[0])
                points = [cards_index_rankings.index(value1), cards_index_rankings.index(kicker1), cards_index_rankings.index(kicker2)]
                return (trips, points)
        else:
            count = count + 1
            points = False
            trips = False
    return (trips, points)



        

def two_pair_check(seven_cards):

    points = []
    indexes = []
    count = 0

    for x in range(0, 6):
        card1 = seven_cards[x]
        value1 = str(card1[0])
        card2 = seven_cards[x+1] 
        value2 = str(card2[0])
        if value1 == value2:
            count = count + 1
            point_number = cards_index_rankings.index(value1)
            points.append(point_number)
            indexes.append(x)


    if count == 2:
        two_pair = True
        if indexes[0] != 0:
            highest = seven_cards[0]
            highest_value = cards_index_rankings.index(str(highest[0]))
        elif indexes[0] == 0 and indexes[1] == 2:
            highest = seven_cards[4]
            highest_value = cards_index_rankings.index(str(highest[0]))
        else:
            highest = seven_cards[3]
            highest_value = cards_index_rankings.index(str(highest[0]))
        points.append(highest_value)
    elif count != 2:
        points = False
        two_pair = False
    return (two_pair, points)
    





def pair_check(seven_cards):
    points = []
    for x in range(0, 6):
        card1 = seven_cards[x]
        value1 = str(card1[0])
        card2 = seven_cards[x+1] 
        value2 = str(card2[0])
        if value1 == value2:
            pair = True
            points.append(cards_index_rankings.index(value1))
            if x == 0:
                 highest1 = seven_cards[2]
                 highest1_value = cards_index_rankings.index(str(highest1[0]))
                 highest2 = seven_cards[3]
                 highest2_value = cards_index_rankings.index(str(highest2[0]))
                 highest3 = seven_cards[4]
                 highest3_value = cards_index_rankings.index(str(highest3[0]))
                 points.extend([highest1_value, highest2_value, highest3_value])
            elif x == 1:
                 highest1 = seven_cards[0]
                 highest1_value = cards_index_rankings.index(str(highest1[0]))
                 highest2 = seven_cards[3]
                 highest2_value = cards_index_rankings.index(str(highest2[0]))
                 highest3 = seven_cards[4]
                 highest3_value = cards_index_rankings.index(str(highest3[0]))
                 points.extend([highest1_value, highest2_value, highest3_value])
            elif x == 2:
                 highest1 = seven_cards[0]
                 highest1_value = cards_index_rankings.index(str(highest1[0]))
                 highest2 = seven_cards[1]
                 highest2_value = cards_index_rankings.index(str(highest2[0]))
                 highest3 = seven_cards[4]
                 highest3_value = cards_index_rankings.index(str(highest3[0]))
                 points.extend([highest1_value, highest2_value, highest3_value])
            elif x >= 3:
                 highest1 = seven_cards[0]
                 highest1_value = cards_index_rankings.index(str(highest1[0]))
                 highest2 = seven_cards[1]
                 highest2_value = cards_index_rankings.index(str(highest2[0]))
                 highest3 = seven_cards[2]
                 highest3_value = cards_index_rankings.index(str(highest3[0]))
                 points.extend([highest1_value, highest2_value, highest3_value])
            return (pair, points)

        else:
            pair = False
    return (pair, points)
    

def high_card_check(seven_cards):
    points=[]
    values = [card[0] for card in seven_cards]
    for x in range(0,5):
        points.append(cards_index_rankings.index(values[x]))
    return points







def evaluate(seven_cards):
    if royal_flush_check(seven_cards):
        points = [9 , 14]
        return points
    result = straight_flush_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [8, tie_breaker]
        return points
    result = quads_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [7]
        points.extend(tie_breaker)
        return points
    result = full_house_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [6]
        points.extend(tie_breaker)
        return points
    result = flush_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [5]
        points.extend(tie_breaker)
        return points
    result = straight_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [4, tie_breaker]
        return points
    result = trips_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [3]
        points.extend(tie_breaker)
        return points
    result = two_pair_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [2]
        points.extend(tie_breaker)
        return points
    result = pair_check(seven_cards)
    check = result[0]
    tie_breaker = result[1]
    if check == True:
        points = [1]
        points.extend(tie_breaker)
        return points
    else:
        tie_breaker = high_card_check(seven_cards)
        points = [0]
        points.extend(tie_breaker)
        return points


















def sort_seven_cards(seven_cards):


    for x in range(0, len(seven_cards)):
        for y in range(0, len(seven_cards) - x - 1):
            card1 = seven_cards[y]
            card2 = seven_cards[y+1]
            if cards.index(str(card1[0])) > cards.index(str(card2[0])):
                temp = card1
                seven_cards[y] = card2
                seven_cards[y+1] = temp
    points = evaluate(seven_cards)

    return points



def form_post_flop_cards(remaining_cards, hand):

    card1 = hand[0:2]
    card2 = hand[2:4]
    seven_cards = remaining_cards + [card1, card2, flop_card1, flop_card2, flop_card3]
    points = sort_seven_cards(seven_cards)
    return points

def form_post_turn_card(remaining_card, hand):

    card1 = hand[0:2]
    card2 = hand[2:4]
    seven_cards = remaining_card + [card1, card2, flop_card1, flop_card2, flop_card3, turn_card]
    points = sort_seven_cards(seven_cards)
    return points



def post_flop_equity():
    count = 0
    n = len(deck_without_flop_cards)
    for index1 in range(n-1):
            for index2 in range(index1 + 1, n):
                count = count + 1
                remaining_cards = [deck_without_flop_cards[index1], deck_without_flop_cards[index2]]

                hand1_points = form_post_flop_cards(list(remaining_cards), hand1)
                hand2_points = form_post_flop_cards(list(remaining_cards), hand2)
                yield hand1_points, hand2_points



def post_turn_equity():
    count = 0
    n = len(deck_without_turn_card)
    for index1 in range(n):
            count = count + 1
            remaining_card = [deck_without_turn_card[index1]]

            hand1_points = form_post_turn_card(list(remaining_card), hand1)
            hand2_points = form_post_turn_card(list(remaining_card), hand2)
            yield hand1_points, hand2_points




def compare_hands(hand1_points, hand2_points):
    hand1_win = 0
    hand2_win = 0
    tie = 0

    if hand1_points[0] > hand2_points[0]:
        hand1_win = 1
    elif hand1_points[0] < hand2_points[0]:
        hand2_win = 1
    else:
        length_hand_1 = len(hand1_points)
        length_hand_2 = len(hand2_points)
        if length_hand_1 == length_hand_2:
            for x in range(1, min(length_hand_1, length_hand_2)):
                if hand1_points[x] > hand2_points[x]:
                    hand1_win = 1
                    break
                elif hand1_points[x] < hand2_points[x]:
                    hand2_win = 1
                    break
            else:
                tie = 1

        
    return(hand1_win, hand2_win, tie)



def add_wins(result, hand1_points_won, hand2_points_won, tie):
    hand1_win = result[0]
    hand2_win = result[1]
    ttie = result[2]
    hand1_points_won += hand1_win
    hand2_points_won += hand2_win
    tie += ttie
    return (hand1_points_won, hand2_points_won, tie)




def final_results(hand1_wins, hand2_wins, ties):
    hand1_percentage = hand1_wins*100/990
    hand2_percentage = hand2_wins*100/990
    ties_percentage = ties*100/990
    return (hand1_percentage, hand2_percentage, ties_percentage) 


def final_turn_results(hand1_wins, hand2_wins, ties):
    hand1_percentage = hand1_wins*100/44
    hand2_percentage = hand2_wins*100/44
    ties_percentage = ties*100/44
    return (hand1_percentage, hand2_percentage, ties_percentage) 



def post_flop_end():
    global hand1_points_won, hand2_points_won, tie
    for hand1_points, hand2_points in post_flop_equity():
        result = compare_hands(hand1_points, hand2_points)
        hand1_points_won, hand2_points_won, tie = add_wins(result, hand1_points_won, hand2_points_won, tie)
    final_result = final_results(hand1_points_won, hand2_points_won, tie)
    hand1_percentage = final_result[0]
    hand2_percentage = final_result[1]
    tie_percentage = final_result[2]
    print(hand1, "-", hand1_percentage, "\n", hand2, "-", hand2_percentage, "\n", "Tie -", tie_percentage)


start_flop_calc = post_flop_end()

hand1_points_won = 0
hand2_points_won = 0
tie = 0


start_turn_calc = turn()
deck_without_turn_card = start_turn_calc[0]
turn_card = start_turn_calc[1]

def post_turn_end():
    global hand1_points_won, hand2_points_won, tie
    for hand1_points, hand2_points in post_turn_equity():
        result = compare_hands(hand1_points, hand2_points)
        hand1_points_won, hand2_points_won, tie = add_wins(result, hand1_points_won, hand2_points_won, tie)
    final_result = final_turn_results(hand1_points_won, hand2_points_won, tie)
    hand1_percentage = final_result[0]
    hand2_percentage = final_result[1]
    tie_percentage = final_result[2]
    print(hand1, "-", hand1_percentage, "\n", hand2, "-", hand2_percentage, "\n", "Tie -", tie_percentage)


start_turn = post_turn_end()