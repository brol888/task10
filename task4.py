# #4 გმირის ქულების სისტემა
# შექმენით Hero კლასი.
# private health, private score.
# staticmethod random_event() -> შემთხვევითი მოვლენა (ქულა ემატება ან ჯანმრთელობა
# აკლდება).

# classmethod from_name(cls, name) -> ქმნის გმირს სახელით.
# მემკვიდრე SuperHero -> დამატებითი ძალა.
# super() გამოიძახეთ მშობლის კონსტრუქტორისთვის.
# თამაში გრძელდება სანამ გმირის health > 0.

import random

class Hero:
    def __init__(self, health, score, name):
        self.name = name
        self.__health = health
        self.__score = score

    @staticmethod
    def random_event():
        event = random.choice(["score", "health"])

        if event == "score":
            points = random.randint(10, 50)
            return ("score", points)
        else:
            damage = random.randint(5, 20)
            return ("health", damage)

    @classmethod
    def from_name(cls, name):
        return cls(100, 0, name)

    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self, value):
        self.__health = value

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value):
        self.__score = value


class SuperHero(Hero):
    def __init__(self, health, score, name, power):
        super().__init__(health, score, name)
        self.power = power

    @classmethod
    def from_name(cls, name, power):
        return cls(100, 0, name, power)


hero = SuperHero.from_name("Batman", "Gun")

while hero.health > 0:
    event_type, value = Hero.random_event()

    if event_type == "score":
        hero.score += value
        print(f"Score +{value}")
    else:
        hero.health -= value
        print(f" Health -{value}")

    print(
        f"Name: {hero.name}, "
        f"Power: {hero.power}, "
        f"Health: {hero.health}, "
        f"Score: {hero.score}"
    )
    print("-" * 30)

print("Game Over!")
print(f"Final Score: {hero.score}")