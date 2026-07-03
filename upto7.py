from deck import Deck
from player import Player
import random
from os import system, name
from time import sleep

def main():
    
    # Set up important variables

    playerList = []
    playerNumber = 4

    for x in range (playerNumber):
        playerList.append(Player(x))

    dealerList = dealerOrder(playerList) 


    # Round loop initially Round increases but after the 7th round the card count decreases and with it so does the round count

    for x in range(1,8):
        round(x, x, playerList, dealerList)
    index = 7
    for x in range(6, 0, -1):
        index = index + 1
        round(x, index, playerList, dealerList)

    # Assessing a winner
    for x in playerList:
        print(x.getPoints())

    placeHolder = 0
    winner = 5
    for x in playerList:
        if x.getPoints() > placeHolder:
            placeHolder = x.getPoints()
            winner = x.getPlayerNumber()
    for x in playerList:
        if x.getPlayerNumber() == winner:
            print("The winner is: ", winner)
            
    
def dealerOrder(playerList):
    # Deciding dealer order through random number generation
    first = random.randint(0,3)
    dealerList = []
    for x in range(0,13):
        dealerList.append(first)
        if first == 3:
            first = 0
        else:
            first = first + 1
    return dealerList
    

def getTrumps(roundNumber):
    # Trumps for each round are always as follows
    if roundNumber == 1 or roundNumber == 5 or roundNumber == 10:
        return "heart"
    elif roundNumber == 2 or roundNumber == 6 or roundNumber == 11:
        return "club"
    elif roundNumber == 3 or roundNumber== 8 or roundNumber == 12:
        return "diamond"
    elif roundNumber == 4 or roundNumber == 9 or roundNumber == 13:
        return "spade"
    elif roundNumber == 7:
        return "no trumps"


def round(cardNumber, roundNumber, playerList, dealerList):
    # Setting up round variables
    trumps = getTrumps(roundNumber)
    cards = Deck()
    cards.shuffleDeck()
    temproundnumber = roundNumber
    # deal each card to each player in the correct order
    for x in range(cardNumber):
        count = 0
        index = dealerList[temproundnumber - 1]
        while count != 4:
            temp = cards.dealCard()
            temp.setPlayerNumber(index)
            playerList[index].addToHand(temp)
            if index == 3:
                index = 0
            else:
                index = index + 1
            count = count + 1

    # Starts the betting
    count = 0
    index = dealerList[temproundnumber - 1]
    if index == 3:
        index = 0
    else:
        index = index + 1
    betsLeft = cardNumber
    while count != 4:
        # Each bet is recorded
        bet = 0
        print(index, "'s turn")
        if count == 3:
            tempnum = 0
            while tempnum == 0:
                if index == 3:
                    bet = random.randint(0,cardNumber)
                    playerList[index].placeBet(bet)
                elif index == 0:
                    # Human player
                    playerList[0].seeHand()
                    print("trumps are: " + trumps)
                    bet = int(input("Please place a bet"))
                    playerList[0].placeBet(bet)
                else:
                    bet = random.randint(0,cardNumber)
                    playerList[index].placeBet(bet)
                tempnum = betsLeft - bet
        # Special cases to prevent crashes
        if index == 3 and count != 3:
            bet = random.randint(0,cardNumber)
            playerList[index].placeBet(bet)
            index = 0
        elif index == 0 and count != 3:
            playerList[0].seeHand()
            print("trumps are: " + trumps)
            bet = int(input("Please place a bet"))
            playerList[0].placeBet(bet)
            index = index + 1
        elif count != 3:
            bet = random.randint(0,cardNumber)
            playerList[index].placeBet(bet)
            index = index + 1
        count = count + 1
        betsLeft = betsLeft - bet
    # Shows everyones bets
    printBets(playerList)
    sleep(5)
    # Setting up round winner variables
    winners = [0, 0, 0, 0]
    placeholder = 0

    while len(playerList[0].getHand()) != 0:
        # Loop plays the round and tallies points stored in winners
        if len(playerList[0].getHand()) == cardNumber:
            placeholder = trick(playerList, dealerList, roundNumber, trumps)
            winners[placeholder] = winners[placeholder] + 1
        else:
            placeholder = trick(playerList, dealerList, placeholder, trumps, placeholder)
            winners[placeholder] = winners[placeholder] + 1
    # Increases point values for the player classes
    for x in range(len(winners)):
        if winners[x] == playerList[x].getBet():
            playerList[x].incrementPoints(10 + winners[x])
        else:
            playerList[x].incrementPoints(winners[x])
    # Prints the points every player has
    for x in playerList:
        print(x.getPoints())

def trick(playerList, dealerList, roundNumber, trumps, winner = 5):
    # Creating trick variables
    pile = []
    temproundnumber = roundNumber
    if winner == 5:  
        temproundnumber = dealerList[temproundnumber - 1]
        if temproundnumber == 3:
            i = 0
        else:
            i = temproundnumber + 1
    else:
        print(winner)
        temproundnumber = winner
        i = temproundnumber
        if temproundnumber == 0:
            temproundnumber = 3
        else:
            temproundnumber = temproundnumber - 1
        print(i)
        print(temproundnumber)
    leading = ""
    
    while i != temproundnumber:
        # Each trick cycle goes as follows:
        # Player is shown their hand
        # First player to place a card down decides the suit
        # Every other player knows the suit to follow and can see the contents of the card pile
        # Player selects a card, if the card is invalid they are forced to pick again unless they have no valid card
        # Trick is calculated to see who wins it
        if i == 0:
            if leading == "":
                playerList[i].seeHand()
                print("you lead, "+ trumps + "s"+ " are trumps")
                card = int(input("Pick a card"))
                while card > playerList[i].getHandLength() or card < 0:
                    print("Out of range try again")
                    print(leading + "s"+ " lead,"+ trumps + "s"+  " are trumps")
                    card = int(input("Pick a card"))
                pile.append(playerList[i].selectCard(card))
                print("Card picked:")
                printCard(pile[-1])
                leading = pile[-1].getType()
            else:
                if playerList[i].checkForLead(leading) == True:
                    option = ""
                    while option != leading:
                        playerList[i].seeHand()
                        print(leading + "s"+ " lead,"+ trumps + "s"+  " are trumps")
                        card = int(input("Pick a card"))
                        while card > playerList[i].getHandLength() or card < 0:
                            print("Out of range try again")
                            print(leading + "s"+ " lead,"+ trumps + "s"+  " are trumps")
                            card = int(input("Pick a card"))
                        pile.append(playerList[i].selectCard(card))
                        print("Card picked:")
                        printCard(pile[-1])
                        option = pile[-1].getType()
                        if option != leading:
                            print("Must follow the leading type: ", leading)
                            playerList[i].addToHand(pile[-1])
                            pile.remove(pile[-1])
                            continue
                else:
                    playerList[i].seeHand()
                    print(leading + "s" + " lead,"+ trumps + "s" + " are trumps")
                    card = int(input("Pick a card"))
                    while card > playerList[i].getHandLength() or card < 0:
                        print("Out of range try again")
                        print(leading + "s"+ " lead,"+ trumps + "s"+  " are trumps")
                        card = int(input("Pick a card"))
                    pile.append(playerList[i].selectCard(card))
                    print("Card picked:")
                    printCard(pile[-1])
        else:
            if leading == "":    
                pile.append(playerList[i].selectCard(randomPick(playerList[i].getHandLength())))
                print("Card picked:")
                printCard(pile[-1])
                leading = pile[-1].getType()
            else:
                if playerList[i].checkForLead(leading) == True:
                    option = ""
                    while option != leading:
                        pile.append(playerList[i].selectCard(randomPick(playerList[i].getHandLength())))
                        option = pile[-1].getType()
                        if option != leading:
                            playerList[i].addToHand(pile[-1])
                            pile.remove(pile[-1])
                            continue
                    print("Card picked:")
                    printCard(pile[-1])
                else:
                    pile.append(playerList[i].selectCard(randomPick(playerList[i].getHandLength())))
                    print("Card picked:")
                    printCard(pile[-1])
        if i == 3:
            i = 0
        else:
            i = i + 1
    # Special case for first round
    if temproundnumber == 0:
        playerList[temproundnumber].seeHand()
        print(leading + "s" + " lead,"+ trumps + "s" + " are trumps")
        card = int(input("Pick a card"))
        while card > playerList[i].getHandLength() or card < 0:
            print("Out of range try again")
            print(leading + "s"+ " lead,"+ trumps + "s"+  " are trumps")
            card = int(input("Pick a card"))
        pile.append(playerList[temproundnumber].selectCard(card))
        print("Card picked:")
        printCard(pile[-1])
    else:
        pile.append(playerList[temproundnumber].selectCard(randomPick(playerList[temproundnumber].getHandLength())))
        print("Card picked:")
        printCard(pile[-1])
    tempInt = 0
    trumpPile = []
    for x in pile:
        if x.getType() == trumps:
            trumpPile.append(x)
    # Winning card calculation
    winningcard = 0
    if len(trumpPile) == 0:
        for x in pile:
            if x.getType() == leading:
                if x.getValue() > tempInt:
                    tempInt = x.getValue()
                    winningcard = x
    else:
        for x in trumpPile:
            if x.getValue() > tempInt:
                tempInt = x.getValue()
                winningcard = x
    print()
    for x in pile:
        printCard(x)
    print()
    # Trick winner is outputted
    print("Winner:")
    printCard(winningcard)
    print(winningcard.getPlayerNumber(), " wins the trick")
    clear()
    return winningcard.getPlayerNumber()
     
def clear():
    # Wait 5 seconds and clear console
    sleep(5)
    if name == "nt":
        _ = system("cls")

    
def printCard(x):
    # Prints the card type and value
    print(x.getType(), x.getValue())

def printBets(playerList):
    # Outputs the bet list
    print()
    for x in range(len(playerList)):
        print( x, "'s bet is: ", playerList[x].getBet())
    print()
    
def bidding(player, cardNumber):
    # Bids the players bets
    player.placeBet(randomPick(cardNumber))

def randomPick(cardNumber):
    # Picks a random bet
    return random.randint(1,cardNumber)

main()    
