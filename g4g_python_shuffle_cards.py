# To shuffle the deck of cards we need to use the shuffle module.
# Import the required module
# Declare a class named Cards which will have variables suites and values, now instead of using self.suites and self.values, we are going to declare them as global variables.
# Declare a class Deck that will have an empty list named mycardset, and the suites and values will be appended to mycardset  list.
# Declare a class ShuffleCards along with a method named shuffle() that would check the number of cards and then shuffles them.
# To remove some cards we will create a popCard() method in ShuffleCards class.

from random import shuffle

class Cards:
    global suites, values
    suites = ['hearts', 'diamonds', 'spades', 'clubs']
    values = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
    
    def __init__(self):
        pass
    
class Deck(Cards):
    def __init__(self):
        Cards.__init__(self)
        self.mycardset = []
        for s in suites:
            for v in values:
                self.mycardset.append(v + " of " + s)

class ShuffleCards(Deck):
    def __init__(self):
        Deck.__init__(self)
    
    def shuffle(self):
        if len(self.mycardset) < 52:
            print("cannot shuffle")
        else:
            shuffle(self.mycardset)
            return self.mycardset
        
    def popCard(self):
        if len(self.mycardset) > 0:
            self.mycardset.pop()
            return self.mycardset
        else:
            return f"Cannot remove more cards from the {len(self.mycardset)} card deck"

objCards = Cards()
objDeck = Deck()
player1Cards = objDeck.mycardset

# print(player1Cards)

objShuffleCards = ShuffleCards()
player2Cards = objShuffleCards.shuffle()

# print(len(player2Cards))
print('\n Removing a card from the deck:', objShuffleCards.popCard())