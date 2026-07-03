# Card class

class Card():
    def __init__(self, cardType, value):
        self.cardType = cardType
        self.value = value
    def getType(self):
        return self.cardType
    def getValue(self):
        return self.value
    def setPlayerNumber(self, x):
        self.playerNumber = x
    def getPlayerNumber(self):
        return self.playerNumber
