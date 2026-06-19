# #3 მარტივი კაზინო თამაში
# შექმენით SlotMachine კლასი.
# გამოიყენეთ staticmethod შემთხვევითი სიმბოლოების დასაგენერირებლად.
# გამოიყენეთ classmethod from_difficulty(level) -> უფრო რთული დონის სლოტები
# მოთამაშე მოიგებს თუ სამივე სიმბოლო დაემთხვევა.

# აუცილებლად გატესტეთ, სცადეთ რამოდენიმე ვარიანტის გაშვება.

from random import randint

class SlotMachine:

    @staticmethod
    def random_generator(start, end):
        num = 0 
        while num < 3: 
            if num == 2:
                print('გილოცავთ მოიგეთ')
            random_num = randint(start, end)
            input_of_user = int(input('შეიყვანეთ ციფრი'))
            if random_num != input_of_user:
                break
            else:
                num += 1 
            

    @classmethod
    def from_difficulty(cls , level):
        if level == 1:
            cls.random_generator(1,5)
        
        if level == 2:
            cls.random_generator(1,10)
        if level == 3:

            cls.random_generator(1,20)

SlotMachine.from_difficulty(2)
