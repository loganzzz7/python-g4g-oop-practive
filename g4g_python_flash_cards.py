# # Example 1:
# # Approach:
# # Take the word and its meaning as input from the user.
# # Create a class named flashcard, use the __init__() function to assign values for Word and Meaning.
# # Now we use the __str__() function to return a string that contains the word and meaning.
# # Store the returned strings in a list named flash.
# # Use a while loop to print all the stored flashcards.

# class FlashCard:
#     def __init__(self, word, meaning):
#         self.word = word
#         self.meaning = meaning
    
#     def __str__(self):
#         return f"Flashcard: word = {self.word} -> meaning = {self.meaning}"

# flash_cards = []
# print("Start making flash cards")

# while (True):
#     word = input("Input the name of the flashcard: ")
#     meaning = input("Input the meaning of the flashcard: ")
    
#     flash_cards.append(FlashCard(word, meaning))
    
#     option = int(input("Input 0 if you want to add another flashcard, else 1 if you are done: "))
    
#     if option == 1:
#         break

# for i in range(len(flash_cards)):
#     print(flash_cards[i])

# Example 2:
# Approach:
# Create a class named flashcard.
# Initialize dictionary fruits using __init__() method.
# Now randomly choose a pair from fruits using choice() method and store the key in variable fruit and value in variable color.
# Now prompt the user to answer the color of the randomly chosen fruit.
# If correct print correct else print wrong.

import random

class flashcard:
    def __init__(self):
        self.pairs = {
            "oop": "Object Oriented Programming",
            "el pez": "fish",
        }

    def quiz(self):
        while (True):
            test = flashcard()
            word, meaning = random.choice(list(test.pairs.items()))

            usr_answer = input(f"Enter the meaning of the {word}: ")

            if usr_answer == meaning:
                print("Goodjob!")
            else:
                print("Wrong answer")

            option = int(input("Type 0 to continue and 1 to stop: "))
            if option == 1:
                break

print("Start the flashcard quiz: ")
fc = flashcard()
fc.quiz()