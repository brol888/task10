# #2 პატარა პროგრამა მონსტრებზე
# თქვენი ვალია შექმნათ მონსტრების ქარხანა სადაც:
# შექმენით Monster კლასი.
# დაამატეთ classmethod create_from_level(level), რომელიც ქმნის მონსტრს სიძლიერის
# მიხედვით.
# სხვადასხვა level -> სხვადასხვა ტიპის მონსტრი.
# შექმენი მინიმუმ 10 მონსტრი რომლებსაც ექნებათ სახელები, სახელები არ უნდა იყოს ბოროტული :)
# (ეს მონსტრები ეხმარებიან ადამიანებს) “აქაც იგივე” არაა საჭირო ზედმეტი ვალიდაციები და პირობის
# ცვლილება. ამ მონახაზში იმუშავეთ თავისუფლად.



class Monster:

    def __init__(self, name, level ):
        self.name = name
        self.level = level
    
    

    def __repr__(self):
        return f'my name is {self.name} and level is {self.level}'
    

    @classmethod
    def create_from_level(cls, level):
        if level <= 10:
            return cls("Sunny", level)
        elif level <= 20:
            return cls("Buddy", level)
        elif level <= 30:
            return cls("Spark", level)
        elif level <= 40:
            return cls("Cloud", level)
        elif level <= 50:
            return cls("River", level)
        elif level <= 60:
            return cls("Forest", level)
        elif level <= 70:
            return cls("Star", level)
        elif level <= 80:
            return cls("Moon", level)
        elif level <= 90:
            return cls("Comet", level)
        else:
            return cls("Aurora", level)
        

monster_list =[

    Monster.create_from_level(2),
    Monster.create_from_level(5),
    Monster.create_from_level(15),
    Monster.create_from_level(25),
    Monster.create_from_level(50),
    Monster.create_from_level(100),
    Monster.create_from_level(22),
    Monster.create_from_level(23),
    Monster.create_from_level(500),
    Monster.create_from_level(60)
]

for i in monster_list:
    print(i)


