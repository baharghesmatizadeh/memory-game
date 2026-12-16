# 🧠 Memory Match Game

A memory card matching game built with **Python** and **Pygame**. The goal is to find all matching pairs of cards before the timer runs out.

The game offers four different board sizes, each with its own difficulty level and time limit. Players can enter their names, compete for higher scores, and track their results through separate leaderboards.

##  Features:

- Four difficulty levels: 4×4, 6×6, 8×8, and 10×10.
- Randomly shuffled cards in every new game.
- Animated card flipping.
- Countdown timer for each difficulty level.
- Move counter and matched-pair tracker.
- Player name input before starting a game.
- Score calculation based on board difficulty and remaining time.
- Separate leaderboards for each board size.
- Automatic score saving using JSON.
- Custom background and card designs.

## 🖼️ Screenshots
<div align="center">
  <img src="assets/gameplay1.png" width="48%" />
  <img src="assets/gameplay2.png" width="48%" />
  <br>
  <img src="assets/gameplay3.png" width="48%" />
  <img src="assets/gameplay4.png" width="48%" />
</div>


## 📁 Project Structure

```text
Memory_Game/
│
├── main.py
├── card.py
├── settings.py
├── requirements.txt
├──  game_bg.jpeg
├── README.md
│
├── assets/
│   ├── gameplay1.png
│   ├── gameplay2.png
│   ├── gameplay3.png
│   ├── gameplay4.png
│   └── cards/
│       └── (optional card images)
│
└── scores.json  (generated automatically)
```

### File Description

| File / Folder | Description |
|---|---|
| `main.py` | Main game logic, menus, timer, score system, and leaderboard. |
| `card.py` | Contains the Card class and handles card drawing, flipping, and animations. |
| `settings.py` | Stores game settings, colors, dimensions, time limits, and card data. |
| `requirements.txt` | Lists the Python packages required to run the game. |
| `assets/` | Contains background and other game images. |
| `assets/cards/` | Optional individual card images. |
| `scores.json` | Stores player scores and leaderboard records. Created automatically. |

## ⚙️ Requirements

Before running the game, make sure you have:

- Python 3 installed.
- pip (Python package installer).
- Pygame.

## 🚀 Installation & Setup

It is recommended to use a virtual environment (`venv`) to keep the project dependencies separate from other Python projects.

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Memory_Game
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows (Command Prompt):**

```bash
venv\Scripts\activate
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the game

```bash
python main.py
```

That's it! The game should now launch.

## 🏆 Scoring System

The game uses a difficulty-based scoring system. Each board size has a different base score:

| Board Size | Base Score |
|---|---:|
| 4×4 | 100 |
| 6×6 | 200 |
| 8×8 | 300 |
| 10×10 | 400 |

An additional speed bonus is awarded based on the time remaining when the player completes the game.

**Final Score = Base Score + (Remaining Time × 2)**

Scores are saved automatically in `scores.json`. Each difficulty level has its own leaderboard, and players are ranked by their final score. If two players have the same score, the player with the shorter completion time ranks higher.

## 🎮 How to Play

1. Launch the game.
2. Select a board size from the main menu.
3. Enter your player name.
4. Click on two cards to reveal them.
5. Find matching pairs to keep them open.
6. Match all pairs before the timer reaches zero.
7. Check your score on the leaderboard!

## 📝 Notes

- The virtual environment must be activated before running the game if you installed Pygame inside it.
- The `scores.json` file is generated automatically after the first successful game.
- Keep the `assets` folder in the project directory so the game can load its images.
- To exit the virtual environment, run:

```bash
deactivate
```