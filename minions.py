from abc import ABC, abstractmethod

class Minion(ABC):

    # init will set the properties when a class is initialized
    def __init__(self, health, armor, magicResist, AttackDamage, value):
        self.name = "common minion"
        self.health = health
        self.armor = armor
        self.magicResist = magicResist
        self.AttackDamage = AttackDamage
        self.value = value

    # encapsulation of related methods such as attack and die + return gold

    # creating an abstract method. This will enforce structure + hide complexity. 
    # @abstractmethod will force developers to implement the attack method enforcing structure
    @abstractmethod
    def attack(self):
        print("Minion attacks")
        return self.AttackDamage
    
    def dieAndReturnGold(self, killed, killer):
        if killed == True:
            if killer == "Hero":
                print(f"{killer} has been awarded {self.value} gold")
            elif killer == "turret" or killer == "minion":
                print(f"team has been awarded {self.value - 10} gold")

    




