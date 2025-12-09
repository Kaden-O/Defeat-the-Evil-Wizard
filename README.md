Defeat the Evil Wizard
A simple turn-based battle game where you face off against an Evil Wizard using one of several unique character classes. Each class has special abilities, defensive techniques, and different stats that change how you play.

1. Purpose of the Project
- This project is designed to demonstrate:
- Object-oriented programming (OOP) using Python
- Class inheritance and method overriding
- Turn-based combat logic
- Status effects, abilities, and randomized damage
- Player decision-making through a text-based game loop
- The goal of the game: Defeat the Evil Wizard before he defeats you.

2. Player Actions (Every Turn)
- On each turn, the player chooses:
- Attack – Deals randomized damage
- Special Ability – Strong class-specific attack
- Heal – Restores 20 HP (cannot exceed max)
- View Stats – Shows your HP / attack
- Second Ability – Defensive ability (evade, shield, invisible, etc.)

3. The Evil Wizard
- After every player turn:
- The wizard regenerates 5 HP
- Then attacks
- He can be blocked, evaded, or tricked depending on the player's abilities

4. Winning the Game
- The battle ends when either:
- Your character reaches 0 HP → You lose
- The wizard reaches 0 HP → Victory!

5. How to run the game
- Make sure you have python installed
- Type wizard.py into the terminal
- The game runs in the terminal