# #1 შექმენი თამაში
# შექმენით Character კლასი (სახელი, სიცოცხლე, ძალა)
# გააკეთეთ მემკვიდრეები: Warrior, Mage, Archer
# გამოიყენეთ super() რომ მშობლის კონსტრუქტორი გამოიძახოთ
# თამაში: ორი გმირი ებრძვის ერთმანეთს (attack() მეთოდი).
# Warrior სჯობს Mage-ს , Mage სჯობს Archer-ს, Archer სჯობს Warrior-ს
# ტესტირების დროს სცადე სამივე ვარიანტი, ანუ როცა ერთმანეთზე გააკეთებინებ შეტევას 1 უნდა
# დამარცხდეს და 1მა გაიმარჯვოს, ეს უნდა გამოიტანო ტერმინალში. ზედმეტი ვალიდაციები და
# პირობის შეცვლა არაა საჭირო. რაც პირობაში წერია ამ მონახაზით გააკეთეთ თავისუფლად.



class Character:
    def __init__(self, name , health, power):
        self._name = name 
        self._health = health
        self._power = power
    
    def attack(self, other):
        
        while self._health > 0 and other._health > 0:
            self._health -= other._power
            other._health -= self._power

        winner = self > 0 if self._health > 0 else other

        print(f'მოგებულია {winner._name} ! ')





class Warrior(Character):
    def __init__(self, name, health, power):
        super().__init__(name, health , power)

class Mage(Character):
    def __init__(self, name, health, power):
        super().__init__(name, health, power)

class Archer(Character):
    def __init__(self, name, health, power):
        super().__init__(name, health, power)


health = 100

Warrior1 = Warrior('nika', health=health, power=10)

Mage1 = Mage('mage', health=health, power=15)

Archer1 = Archer('archer', health=health, power=25)
Warrior1.attack(Mage1)
Warrior1.attack(Archer1)
