from minions import Minion

# Use of inheritance
class RangedMinion(Minion):

    def __init__(self, health, armor, magicResist, AttackDamage, value, attackRange, attackSpeed, magicDamage):
        super().__init__(health, armor, magicResist, AttackDamage, value)
        self.name = "Ranged Minion"
        self.range = attackRange
        self.attackSpeed = attackSpeed
        self.magicDamage = magicDamage

    # Method Overriding ( a form of polymorphism )
    def attack(self):
        print(f"Ranged minion can perform ranged attacks at {self.range} dealing {self.magicDamage} magic damage.")


# More inheritance to create special ranged minions. Polymorphism being used here
class FireMinion(RangedMinion):
    
    def __init__(self):
        super().__init__(100, 20, 10, 50, 100, 30, 20, 0)
        self.name = "Fire cannon minion"

    # Method overriding for polymorphism
    def attack(self):
        print(f"The {self.name} deals extra damage to towers. It has {self.AttackDamage} physical damage at range {self.range}")


class IceMinion(RangedMinion):
    def __init__(self):
        super().__init__(100, 10, 5, 0, 100, 30, 20, 50)
        self.name = "Ice mage minion"

    def attack(self):
        print(f"The {self.name} deals slows and deals extra damage to other minions and heroes. It has {self.magicDamage} magic damage at range {self.range}")


minion4 = FireMinion()
minion5 = IceMinion()

minion4.attack()
minion5.attack()

minion5.dieAndReturnGold(True, "Hero")
minion4.dieAndReturnGold(True, "Hero")