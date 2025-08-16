# **🎮 World of Games**

Welcome to the (World of Games) This repository hosts a collection of interactive, console-based games developed in Python. It's a fun way to demonstrate fundamental programming concepts through engaging gameplay.


## **Table of Contents**

* # 🌟 Features 
    * Common Features
    * Dice Rolling Guessing Game
    * Rock-Paper-Scissors Game
    * Battle in Terminal Game
* # 🚀 Getting Started
    * Prerequisites 
    * How to Run
* # 🕹️ How to Play  
    * Main Menu
    * Dice Rolling Guessing Game  
    * Rock-Paper-Scissors Game
* # Battle in Terminal Game
* # 🤖 Game Logic
* # 💻 Technologies Used
* # 🤝 Contributing
* # 📜 License



## **🌟 Features**

### **Common Features**

* **Console-Based Interface:** All games run directly in your terminal, providing a straightforward interactive experience.  
* **User-Friendly Prompts:** Clear instructions and prompts guide the user through each game.  
* **Input Validation:** Robust checks ensure users enter valid choices, enhancing gameplay reliability.  
* **Looping Gameplay:** Games can be played multiple times in a single session until the user chooses to exit.

### **Dice Rolling Guessing Game**

* **Random Dice Roll:** Generates a random number between 1 and 6 for each round.  
* **Guessing Challenge:** Players attempt to guess the rolled number.  
* **Instant Feedback:** Provides immediate results indicating a win or loss.

### **Rock-Paper-Scissors Game**

* **Classic Gameplay:** A faithful implementation of the timeless Rock-Paper-Scissors game.  
* **Computer Opponent:** Play against an AI opponent that makes random choices.  
* **Win/Loss/Tie Conditions:** Clearly determines the outcome of each round based on classic rules.

### **Battle in Terminal Game**

* **Turn-Based Combat:** Engage in a strategic battle against the computer.  
* **Attack and Defense Options:** Players can choose to attack to deal damage or defend to mitigate incoming damage.  
* **Health Tracking:** Both player and computer have health points (HP) that decrease with damage.  
* **Dynamic Damage:** Damage dealt is randomized within a range, adding an element of unpredictability.


## **🚀 Getting Started**

### **Prerequisites**

You need to have **Python 3.x** installed on your system to run these games.

### **How to Run**

1. **Clone the repository** to your local machine:  
   git clone https://github.com/Yashsaini325/Terminal_Games.git
  
2. **Navigate** to the project directory in your terminal or command prompt:  
   cd World-of-Games

3. **Execute the main game script** using Python:  
   python world\_of\_games.py


## **🕹️ How to Play**

### **Main Menu**

Upon running world_of_games.py, you'll be presented with a main menu:

* Press S to **Show the games** available.  
* Press E to **Exit** the World of Games.

Once you press S, you can select a specific game by entering its corresponding number.

### **Dice Rolling Guessing Game**

1. Select option 1 from the main menu.  
2. Choose Yes when asked if you want to play.  
3. Press D to roll the dice.  
4. Enter your **guess** (a number between 1 and 6).  
5. The game will reveal if your guess was correct.

### **Rock-Paper-Scissors Game**

1. Select option 2 from the main menu.  
2. Choose Yes when asked if you want to play.  
3. Enter your choice: R for Rock, P for Paper, or S for Scissors.  
4. The computer will make its move, and the winner will be declared.

### **Battle in Terminal Game**

1. Select option 3 from the main menu.  
2. Choose Yes when asked if you want to play.  
3. Enter your **player name**.  
4. During your turn, choose to Attack (to deal damage) or Defence (to reduce incoming damage).  
5. Keep an eye on the HP (Health Points) of both you and the computer. The game ends when one player's HP drops to 0 or below.


## **🤖 Game Logic**

Each game is implemented as a Python function, encapsulated within an infinite while loop that allows for continuous play until the user decides to exit. Key logical components include:

* **random module:** Used extensively for dice rolls, computer choices (Rock-Paper-Scissors), and damage calculation in the battle game.  
* **time module:** Incorporated to introduce pauses (time.sleep()), enhancing the user experience by simulating thinking or action delays.  
* **input() and print():** Utilized for all user interaction and displaying game messages.  
* **while loops:** Employed for game rounds, input validation, and managing the main game loop.  
* **if-elif-else statements:** Crucial for determining game outcomes (win/lose/tie), validating input, and managing battle turns and damage.


## **💻 Technologies Used**

* **Python 3.x**  
  * Built-in functions: input(), print(), int(), capitalize(), title()  
  * Standard library modules: random, time


## **🤝 Contributing**

We welcome contributions to the World of Games\! If you have ideas for new games, feature enhancements, or bug fixes, please feel free to:

1. **Fork** the repository.  
2. **Create a new branch** (git checkout \-b feature/AmazingFeature).  
3. **Commit your changes** (git commit \-m 'Add some AmazingFeature').  
4. **Push to the branch** (git push origin feature/AmazingFeature).  
5. **Open a Pull Request**.


## **📜 License**

This project is open-source and available under the **MIT License**.