# Plater class
from hand import Hand

class Player():
    def __init__(self, playerNumbers):
        self.hand = Hand()
        self.bet = 0
        self.points = 0
        self.playerNumber = playerNumbers
        
    def incrementPoints(self,x):
        self.points = self.points + x
            
    def getPoints(self):
        return self.points
    
    def addToHand(self, x):
        self.hand.addCard(x)
    
    def getPlayerNumber(self):
        return self.playerNumber
    
    def checkForLead(self, i):
        for x in self.hand.cards:
            if x.getType() == i:
                return True
    
    def getHand(self):
        return self.hand.cards

    def getHandLength(self):
        return len(self.hand.cards)
    
    def placeBet(self, x):
        self.bet = x
    
    def getBet(self):
        return self.bet
    
    def seeHand(self):
        return self.hand.printHand()
    
    def selectCard(self,x):
        return self.hand.pickCard(x)
    
    
        


