import random
# importing random for attack

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        # I added status variables to track these effects
        self.evading = False # for Archer
        self.shielded = False # for Paladin
        self.invisible = False # for Mage
        self.munching = False # for Warrior
        
    # I added a heal() method to restore health. It prevents health from going above the character’s maximum health.
    def heal(self):
        heal_amount = 20
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} heals for {heal_amount} HP!")

    # I modified the attack() method so that each attack deals a random amount of damage within a small range. This makes combat more dynamic.
    # I updated the attack() method so that it checks for second ability status. 
    # If the opponent is evading, the attack does no damage. 
    # If the opponent is shielded, the attack is blocked. After the attack, the status resets.
    def attack(self, opponent):
        # Player evasion check
        if opponent.evading:
            print(f"{opponent.name} evaded the attack!")
            opponent.evading = False
            return
        
        # Player shield check
        if opponent.shielded:
            print(f"{opponent.name}'s shield blocked all damage!")
            opponent.shielded = False
            return
        
        # Player invisible check
        if opponent.invisible:
            print(f"{self.name} can't see {opponent.name} and missed their attack!")
            opponent.invisible = False
            return
        
        # Player much check
        if opponent.munching:
            print(f"{self.name} attacks but {opponent.name} eats the attack for dinner!")
            opponent.munching = False
            return
        
        # Randomized damage
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        
        if opponent.health <= 0:
            print(f"Oh No!!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
        
    # I added a special_ability() method to each character class. 
    # Each class has a unique ability that deals a stronger attack than the normal attack. 
    # I also updated the battle menu so that choosing option 2 triggers the character’s special ability.
    def special_ability(self, opponent):
        # Warrior uses a strong attack called Power Strike
        damage = 40
        opponent.health -= damage
        print(f"{self.name} uses POWER STRIKE for {damage} damage!")
        
    # I added a second unique ability for the Warrior.
    # Taking a seat at the dinner table allows for the warrior to eat the next attck.
    def secondary_ability(self):
        self.munching = True
        print(f"{self.name} takes a seat at the dinner table.")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
        
    def special_ability(self, opponent):
        # Mage casts a strong spell
        damage = 45
        opponent.health -= damage
        print(f"{self.name} casts FIREBALL for {damage} damage!")
        
    # I added a second unique ability for the Mage.
    # Invisibility Cloak allows the mage to vanish making the EvilWizard miss his next attack.
    def secondary_ability(self):
        self.invisible = True
        print(f"{self.name} puts on Invisibility Cloak!")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer class
# I created a new Archer class that inherits from Character and added it to the character creation menu.
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=20)
        
    def special_ability(self, opponent):
        # Archer shoots two arrows (double hit)
        damage1 = 15
        damage2 = 15
        total = damage1 + damage2
        opponent.health -= total
        print(f"{self.name} uses QUICK SHOT for {damage1} + {damage2} = {total} damage!")
       
    # I added a second unique ability for the Archer. 
    # Evade allows the Archer to avoid the next attack.
    def secondary_ability(self):
        self.evading = True
        print(f"{self.name} prepares to evade the next attack!")

# Create Paladin class
# The Paladin class inherits from Character and starts with higher health and moderate attack power.
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=22)
        
    def special_ability(self, opponent):
        # Paladin deals holy damage
        damage = 35
        opponent.health -= damage
        print(f"{self.name} uses HOLY STRIKE for {damage} damage!")
        
    # I added a second unique ability for the Paladin.
    # Divine Shield lets the Paladin block the next attack.
    def secondary_ability(self):
        self.shielded = True
        print(f"{self.name} activates DIVINE SHIELD!")



def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)  # Implement Archer class
    elif class_choice == '4':
        return Paladin(name)  # Implement Paladin class
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

# I finalized the battle loop to handle player actions such as attacking, healing, using abilities, or viewing stats.
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")
        
        # I added the second ability menu option to allow characters to use special defensive moves.
        print("5. Use Second Ability")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            player.special_ability(wizard)  # Implement special abilities
        elif choice == '3':
            player.heal()  # I replaced the pass with player.heal(), so choosing option 3 actually heals the character.
        elif choice == '4':
            player.display_stats()
        # Updated the menu to let the player use the second unique ability.
        elif choice == '5':
            player.secondary_ability()
        else:
            print("Invalid choice. Try again.")

        # The Evil Wizard regenerates health and attacks the player after each turn.
        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        # Defeat message if the Wizard wins.
        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    # Victory message if the player wins.
    if wizard.health <= 0:
        print(f"Victory!!! {wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()