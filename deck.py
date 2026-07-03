# Deck class
from card import Card
import random

class Deck():
    def __init__(self):
        self.cards = []
        typer = ""
        val = 0
        for x in range(52):
            if x < 13:
                typer = "heart"
                val = x+2
            elif x >= 13 and x < 26:
                typer = "club"
                val = x+2 - 13
            elif x < 39 and x >= 26:
                typer = "diamond"
                val = x+2 - 26
            else:
                typer = "spade"
                val = x+2 - 39
            self.cards.append(Card(typer,val))
        
    def getDeck(self):
        return self.cards    
    
    def shuffleDeck(self):
        for x in range (1000):
            y = random.randint(0,len(self.cards)-1)
            z = random.randint(0,len(self.cards)-1)
            PlaceHolder = self.cards[y]
            self.cards[y] = self.cards[z]
            self.cards[z] = PlaceHolder
            
            
        
    def dealCard(self):
        returnVal = self.cards[0]
        self.cards.remove(returnVal)
        return returnVal
    
    
        
    
