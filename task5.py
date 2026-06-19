# #5 პროგრამა კარტზე
# Card კლასი (rank, suit).
# Deck კლასი -> private cards list.
# classmethod create_standard_deck() აბრუნებს სტანდარტულ 52 კარტიან დასტას.
# staticmethod shuffle(cards) აურევს კარტებს.
# მოთამაშე იღებს 5 კარტს და ამოწმებს, აქვს თუ არა “მარტივი კომბინაცია” (მაგ: ორი ერთნაირი)
# აუცილებლად გატესტეთ კოდი, შეასრულეთ მხოლოდ პირობაში მოცემული ვარიანტი, არაა საჭირო
# დამატება.

from random import choice
from dataclasses import dataclass

@dataclass
class Card:
    rank = ["Spades", "Hearts", "Diamonds", "Clubs"]
    suit = ["A", "2", "3", "4", "5", "6", "7",
                 "8", "9", "10", "J", "Q", "K"]


class Deck:
    def __init__(self, card_list : list):
        self.__card_list = card_list

    @property
    def card(self):
        return self.__card_list

    @classmethod
    def create_standard_deck(cls):

        cards = [(first , second) for first in Card.rank for second in Card.suit]
        return cls(cards)
    
    @staticmethod
    def get_random(card_list):
        empty_list = []
        for i in range(5):
            random_card = choice(card_list)
            card_list.remove(random_card)
            empty_list.append(random_card)
            
        return empty_list




card_list = Deck.create_standard_deck()
card_list.__card_list


card_list.get_random(card_list.card)







    