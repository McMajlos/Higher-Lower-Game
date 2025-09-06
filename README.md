# Higher Lower Game 🎮

A fun Python implementation of the popular "Higher or Lower" guessing game where players compare the follower counts of famous personalities, brands, and entities on social media platforms.

## 🎯 How to Play

1. The game presents you with two options: Person/Brand A and Person/Brand B
2. Each option shows the name, description, and country of origin
3. Your task is to guess which one has **more followers** on social media
4. Type 'A' if you think option A has more followers, or 'B' for option B
5. Keep guessing correctly to increase your score!
6. The game ends when you make an incorrect guess
7. You can choose to play again after each game

## 🚀 Getting Started

### Prerequisites
- Python 3.6 or higher

### Installation
1. Clone this repository or download the files:
   ```bash
   git clone <your-repo-url>
   cd higher-lower-game
   ```

2. Run the game:
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
higher-lower-game/
│
├── main.py          # Main game logic and functions
├── game_data.py     # Dataset of personalities and their follower counts
├── art.py          # ASCII art for game visuals
└── README.md       # Project documentation
```

## 🎮 Game Features

- **Interactive Gameplay**: Simple command-line interface with clear prompts
- **Score Tracking**: Keep track of your consecutive correct guesses
- **Replay Option**: Play multiple rounds without restarting the program
- **Rich Dataset**: Includes celebrities, athletes, brands, and public figures
- **ASCII Art**: Beautiful text-based graphics for enhanced visual experience

## 🔧 Code Overview

### Main Components

#### `main.py`
- **`game()`**: Main game loop that handles the entire game flow
- **`compare(a, b)`**: Compares follower counts and returns the correct answer
- **`comparison(a, b, art)`**: Displays the comparison options with ASCII art

#### `game_data.py`
- Contains a comprehensive dataset of famous personalities and brands
- Each entry includes name, follower count, description, and country

#### `art.py`
- ASCII art for the game logo and VS separator
- Enhances the visual appeal of the command-line interface

## 📊 Sample Data Format

Each entry in the dataset follows this structure:
```python
{
    'name': 'Cristiano Ronaldo',
    'follower_count': 215,
    'description': 'Footballer',
    'country': 'Portugal'
}
```

## 🎯 Game Screenshots

```
    __  ___       __             
   / / / (_)___ _/ /_  ___  _____
  / /_/ / / __ `/ __ \/ _ \/ ___/
 / __  / / /_/ / / / /  __/ /    
/_/ ///_/\__, /_/ /_/\___/_/     
   / /  /____/_      _____  _____
  / /   / __ \ | /| / / _ \/ ___/
 / /___/ /_/ / |/ |/ /  __/ /    
/_____/\____/|__/|__/\___/_/     

Compare A: Instagram, Social media platform, from United States.
 _    __    
| |  / /____
| | / / ___/
| |/ (__  ) 
|___/____(_)

Against B: Cristiano Ronaldo, Footballer, from Portugal.
Who has more followers? Type 'A' or 'B': 
```

## 🔄 Game Flow

1. **Initialization**: Game starts with logo display and score set to 0
2. **Round Setup**: Two random entries are selected from the dataset
3. **Comparison Display**: Both options are presented to the player
4. **User Input**: Player enters their guess ('A' or 'B')
5. **Result Check**: Game compares actual follower counts
6. **Score Update**: Correct guess increases score, wrong guess ends game
7. **Replay Option**: Player can choose to start a new game

## 🛠️ Customization

### Adding New Data
To add new personalities or brands to the game:

1. Open `game_data.py`
2. Add a new dictionary to the `data` list:
   ```python
   {
       'name': 'New Celebrity',
       'follower_count': 150,
       'description': 'Their profession',
       'country': 'Their country'
   }
   ```

### Modifying Game Rules
- Change scoring system in the `game()` function
- Modify comparison logic in the `compare()` function
- Update display format in the `comparison()` function

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🎓 Educational Purpose

This project is part of the "100 Days of Python" challenge and serves as a great example for learning:
- Python functions and control flow
- Data structures (lists and dictionaries)
- User input handling
- Game logic implementation
- Code organization and modularity

**Enjoy playing the Higher Lower Game! 🎉**

*Made with ❤️ as part of the 100 Days of Python challenge*