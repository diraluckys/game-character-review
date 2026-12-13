import os

TEXT = "★☆☆☆☆ He has died to the same spike pit 47 times, refuses to read the tutorial, and left me standing in a wall for six hours while he made tea."
assert 1 <= len(TEXT) <= 199 and TEXT.strip()
# Gate: 1-199 chars, one line — the character rates the player, not the game.

os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(TEXT)
