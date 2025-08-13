# Turtle Crossing Game

A Python-based game inspired by Frogger, where the player controls a turtle to cross a busy road while avoiding cars. The game uses the Turtle graphics library for rendering. The player moves the turtle upward, and cars spawn randomly, moving across the screen. The game resets the turtle's position upon collision with a car or reaching the finish line.

Note: The `scoreboard.py` file is currently a stub and does not display scores or levels. It can be extended for full functionality.

## Table of Contents
- [Features](#features)
- [Files](#files)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [Controls](#controls)
- [Gameplay](#gameplay)
- [Future Improvements](#future-improvements)
- [License](#license)

## Features

- **Player Movement**: Control the turtle to move upward using the Up arrow key.
- **Car Generation**: Cars spawn randomly every 6th loop iteration and move left across the screen.
- **Collision Detection**: Resets the turtle to the starting position if it collides with a car or reaches the finish line.
- **Simple Graphics**: Uses Turtle for rendering the turtle and cars with random colors.

## Files

- `main.py`: Main game loop, screen setup, and car spawning logic.
- `player.py`: Player class for controlling the turtle's movement and reset.
- `car_manager.py`: CarManager class for generating and moving cars.
- `scoreboard.py`: Scoreboard class (currently a stub, not integrated).

## Requirements

- Python 3.x
- Turtle module (included in standard Python library)

## How to Run

1. Ensure Python is installed on your system.
2. Clone the repository:
   ```bash
   git clone https://github.com/remi23242/Turtle-Crossing-Game.git
   ```
3. Navigate to the project directory:
   ```bash
   cd Turtle-Crossing-Game
   ```
4. Run the game:
   ```bash
   python main.py
   ```

## Controls

- **Up Arrow**: Move the turtle upward.

## Gameplay

- The turtle starts at the bottom of the screen (0, -280).
- Press the Up arrow key to move the turtle forward by 10 units.
- Cars spawn randomly on the right side of the screen and move left.
- If the turtle collides with a car (distance < 25 units), it resets to the starting position.
- If the turtle reaches the finish line (y ≥ 280), it resets to the starting position.
- The game continues indefinitely until manually stopped.

## Future Improvements

- Implement the `Scoreboard` class to track and display levels or scores.
- Add level progression (e.g., increase car speed with `MOVE_INCREMENT` after each crossing).
- Introduce a game over condition (e.g., limited lives).
- Add visual feedback for collisions or successful crossings.
- Include sound effects for movement, collisions, or level completion.

## License

This project is open-source and available under the MIT License.