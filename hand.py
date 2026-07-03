#Hand Class
import card

class Hand():
    def __init__(self):
        self.cards = []
        
    def addCard(self, x):
        self.cards.append(x)
    
    def pickCard(self,x):
        x = x - 1
        temp = self.cards[x]
        self.cards.remove(temp)
        return temp
    
    def printHand(self):
        index = 0
        for x in self.cards:
            index = index + 1
            print(index, ". " ,x.getType(), x.getValue())
            
        

