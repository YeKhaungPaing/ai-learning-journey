# Game 01: Treasure Robot
# A robot lives on a line of 6 squares. The treasure is at the far right.
# Nobody tells the robot where the treasure is. It has to LEARN by trying.
#
#   square:  0   1   2   3   4   5
#            R   .   .   .   .   T
#
# Run it:  python 01_treasure_robot.py   (no installs needed)

import random

random.seed(1)  # makes the "random" choices the same every run, so your output matches the lesson

# ---------- 1. The game ----------
NUM_SQUARES = 6
TREASURE = 5                  # the treasure is on the last square
ACTIONS = ["left", "right"]   # the only two moves the robot can make


def take_step(position, action):
    """Move the robot. Return (new_position, reward, game_over)."""
    if action == "left":
        position = max(0, position - 1)              # can't walk off the left edge
    else:
        position = min(NUM_SQUARES - 1, position + 1)  # can't walk off the right edge

    if position == TREASURE:
        return position, 10, True    # found it! +10 points, game over
    return position, -1, False       # every other step costs 1 point (so it learns to hurry)


def draw(position):
    """Print the line, e.g.  . . R . . T"""
    row = ""
    for square in range(NUM_SQUARES):
        if square == position:
            row += "R "
        elif square == TREASURE:
            row += "T "
        else:
            row += ". "
    print(row)


# ---------- 2. The robot's "brain": a score table ----------
# For every square, the robot keeps a score for each move.
# A high score means "from here, this move worked out well before".
# It starts knowing nothing, so every score is 0.
scores = []
for square in range(NUM_SQUARES):
    scores.append({"left": 0.0, "right": 0.0})


def pick_action(position, explore_chance):
    """Usually pick the move with the best score. Sometimes pick randomly, to try new things."""
    left = scores[position]["left"]
    right = scores[position]["right"]
    if random.random() < explore_chance or left == right:
        return random.choice(ACTIONS)    # explore: just try something
    if right > left:
        return "right"                   # exploit: use what you've learned
    return "left"


# ---------- 3. Learning ----------
LEARNING_SPEED = 0.5   # how much one new experience changes the old score (0 = never, 1 = fully)
FUTURE_CARE = 0.9      # how much the robot cares about rewards that come later (0 = not at all)


def learn(position, action, reward, new_position, game_over):
    """Update one score after one step. This line is the whole 'AI'."""
    if game_over:
        best_next = 0                                 # nothing comes after the treasure
    else:
        best_next = max(scores[new_position].values())  # best score from where I landed

    target = reward + FUTURE_CARE * best_next         # what this move was actually worth
    old = scores[position][action]
    scores[position][action] = old + LEARNING_SPEED * (target - old)  # nudge old score toward target


def play_one_game(explore_chance, show=False):
    """Play from square 0 until the treasure is found. Return how many steps it took."""
    position = 0
    steps = 0
    if show:
        draw(position)
    while True:
        action = pick_action(position, explore_chance)
        new_position, reward, game_over = take_step(position, action)
        learn(position, action, reward, new_position, game_over)
        position = new_position
        steps += 1
        if show:
            draw(position)
        if game_over:
            return steps


# ---------- 4. Watch it learn ----------
print("=== Game 1: the robot knows nothing yet ===")
steps = play_one_game(explore_chance=1.0, show=True)
print("Took", steps, "steps\n")

print("=== Training: 30 more games ===")
for game in range(2, 32):
    steps = play_one_game(explore_chance=0.2)
    if game <= 6 or game % 5 == 0:
        print("Game", game, "took", steps, "steps")

print("\n=== The robot's score table after training ===")
for square in range(NUM_SQUARES - 1):
    s = scores[square]
    print("square", square, "  left:", round(s["left"], 1), "  right:", round(s["right"], 1))

print("\n=== Final game: no random moves, just what it learned ===")
steps = play_one_game(explore_chance=0.0, show=True)
print("Took", steps, "steps (the fastest possible is 5)")
