
import pygame

# Window settings
WIDTH = 1000
HEIGHT = 800
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (40, 25, 60)

PURPLE = (130, 75, 180)
DARK_PURPLE = (75, 40, 110)

PINK = (245, 130, 190)
LIGHT_PINK = (255, 220, 235)

GREEN = (100, 210, 150)
RED = (240, 90, 110)
GOLD = (255, 215, 100)

# Card settings
GAP = 10
FLIP_SPEED = 0.15

# Time limits (seconds)
TIME_LIMITS = {
    4: 120,
    6: 240,
    8: 300,
    10: 460
}

# Background image
BACKGROUND_PATH = "assets/game_bg.jpeg"

# Card symbols
ITEMS = [
    ("cat", "🐱"),
    ("dog", "🐶"),
    ("rabbit", "🐰"),
    ("panda", "🐼"),
    ("fox", "🦊"),
    ("bear", "🐻"),
    ("lion", "🦁"),
    ("tiger", "🐯"),
    ("koala", "🐨"),
    ("monkey", "🐵"),
    ("frog", "🐸"),
    ("owl", "🦉"),
    ("apple", "🍎"),
    ("banana", "🍌"),
    ("strawberry", "🍓"),
    ("orange", "🍊"),
    ("grapes", "🍇"),
    ("watermelon", "🍉"),
    ("cherry", "🍒"),
    ("peach", "🍑"),
    ("cake", "🍰"),
    ("donut", "🍩"),
    ("cookie", "🍪"),
    ("cupcake", "🧁"),
    ("pizza", "🍕"),
    ("burger", "🍔"),
    ("candy", "🍬"),
    ("chocolate", "🍫"),
    ("icecream", "🍦"),
    ("popcorn", "🍿"),
    ("rose", "🌹"),
    ("sunflower", "🌻"),
    ("tulip", "🌷"),
    ("cactus", "🌵"),
    ("clover", "🍀"),
    ("star", "⭐"),
    ("moon", "🌙"),
    ("sun", "☀️"),
    ("rainbow", "🌈"),
    ("cloud", "☁️"),
    ("heart", "❤️"),
    ("butterfly", "🦋"),
    ("bee", "🐝"),
    ("ladybug", "🐞"),
    ("shell", "🐚"),
    ("crown", "👑"),
    ("gift", "🎁"),
    ("balloon", "🎈"),
    ("diamond", "💎"),
    ("music", "🎵")
]
