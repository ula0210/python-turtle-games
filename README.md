# Python Turtle Games Collection

A collection of interactive games and applications built with Python's Turtle graphics. This repository showcases Object-Oriented Programming, real-time game loops, and data-driven application logic.

## Project Structure

Each directory contains a standalone project with its own logic and assets.

### 1. Pong Game
A classic arcade implementation.
- **Key Features:** Two-player local multiplayer, precise collision physics, and dynamic score tracking.
- **OOP implementation:** Separate classes for the ball, paddles, and scoreboard.

### 2. Turtle Crossing
A "Frogger-style" capstone project.
- **Key Features:** Increasing difficulty levels, randomized car generation, and collision management.
- **Logic:** Demonstrates class inheritance and complex automated movement logic.

### 3. Turtle Race
A randomized simulation with user interaction.
- **Key Features:** Multi-instance object management and a user betting system.
- **Technical Highlight:** Efficient use of loops to manage multiple independent Turtle objects simultaneously.

### 4. U.S. States Game
A data-driven geography quiz.
- **Key Features:** Interactive map interface, real-time score tracking, and a "learning mode" that exports missing states to a CSV file.
- **Technical Highlight:** Integration of the **Pandas** library for CSV data manipulation and coordinate-based text rendering.



## Technical Highlights
- **Object-Oriented Programming:** Extensive use of classes and inheritance to keep code modular and dry.
- **Data Persistence:** Reading and writing to external files (.csv) to save user progress.
- **Event Handling:** Capturing user input via keyboard and screen text prompts.

## Requirements
- **Python 3.x**
- **Pandas** (Required for the U.S. States Game)

## Installation and Execution
1. Clone the repository to your local machine.
2. Install necessary dependencies:
   ```bash
   pip install pandas
3. Navigate to the specific game directory.
4. Execute the main script:
   python main.py