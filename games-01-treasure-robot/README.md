# Game 01: Treasure Robot 🤖💎

**No installs. No API key. Just Python.**

Before we teach an AI to walk, we teach it something much smaller: walk down a hallway and find the treasure. The idea you learn here, called **reinforcement learning**, is the exact same idea used to teach robots to walk. Walking just has more squares and more moves.

---

## Step 1: The big idea, with no code

Think about how a dog learns a trick.

1. The dog does something (sits).
2. You give it a treat (a **reward**).
3. Next time, it's a bit more likely to sit.

Nobody explains to the dog *why* sitting is good. It just learns that "sit → treat". That's it. That's reinforcement learning.

Normal programming: **you** write the rules (`if wall: turn left`).
Reinforcement learning: you only give **points**, and the program finds the rules by itself.

---

## Step 2: The game

The robot `R` stands on square 0. The treasure `T` is on square 5.

```
square:  0   1   2   3   4   5
         R   .   .   .   .   T
```

- The robot can move **left** or **right**. That's all.
- Reaching the treasure gives **+10 points**.
- Every other step gives **-1 point**. (This makes it want to be quick, not wander around.)

The robot does **not** know the treasure is on the right. To it, "left" and "right" are just two buttons.

---

## Step 3: The robot's brain is just a table

The robot keeps a **score table**. For every square, it has a score for "left" and a score for "right". At the start every score is 0, because it knows nothing.

| Square | Score for left | Score for right |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| ... | ... | ... |

When it has to choose, it picks the move with the **higher score**. After every step, it **updates** the score of the move it just made. Over many games, the table fills up with good numbers.

In real ML this table is called a **Q-table**, and this whole method is called **Q-learning**. You'll see those words online, so it's good to know them. But in our code we just call it `scores`.

---

## Step 4: Words you need

| Word | What it means | In our game |
|---|---|---|
| **Agent** | The thing that learns | The robot |
| **Environment** | The world it lives in | The 6-square hallway |
| **State** | Where things are right now | Which square the robot is on |
| **Action** | A move it can make | `"left"` or `"right"` |
| **Reward** | Points after a move | +10 at treasure, -1 otherwise |
| **Episode** | One full game, start to end | Walk from square 0 until the treasure |

---

## Step 5: The code, piece by piece

The full program is [`01_treasure_robot.py`](01_treasure_robot.py). Here's what each part does.

### Part 1: The game rules

```python
def take_step(position, action):
    if action == "left":
        position = max(0, position - 1)              # can't walk off the left edge
    else:
        position = min(NUM_SQUARES - 1, position + 1)  # can't walk off the right edge

    if position == TREASURE:
        return position, 10, True    # found it! +10 points, game over
    return position, -1, False       # every other step costs 1 point
```

You give it where the robot is and which move it makes. It gives back three things: the new square, the points, and whether the game is over. `max(0, ...)` just means "don't go below 0", so the robot bumps into the wall instead of falling off.

This part has **no AI in it**. It's just the game.

### Part 2: The brain

```python
scores = []
for square in range(NUM_SQUARES):
    scores.append({"left": 0.0, "right": 0.0})
```

A list with 6 dictionaries, one per square. `scores[3]["right"]` means "how good is moving right when I'm on square 3?".

### Part 3: Choosing a move

```python
def pick_action(position, explore_chance):
    left = scores[position]["left"]
    right = scores[position]["right"]
    if random.random() < explore_chance or left == right:
        return random.choice(ACTIONS)    # explore: just try something
    if right > left:
        return "right"                   # exploit: use what you've learned
    return "left"
```

`random.random()` gives a random number between 0 and 1. So if `explore_chance` is `0.2`, the robot picks a random move 20% of the time, and the best-scoring move 80% of the time.

Why random moves on purpose? Imagine you always eat at the same restaurant because it was okay once. You'll never find the amazing one down the street. Trying random things sometimes is called **exploring**. Using what you know is called **exploiting**. Every learning AI needs a bit of both.

### Part 4: Learning (the actual AI, 4 lines)

```python
def learn(position, action, reward, new_position, game_over):
    if game_over:
        best_next = 0
    else:
        best_next = max(scores[new_position].values())

    target = reward + FUTURE_CARE * best_next
    old = scores[position][action]
    scores[position][action] = old + LEARNING_SPEED * (target - old)
```

Read it like a sentence:

1. **`best_next`**: "From the square I landed on, what's the best score I know?"
2. **`target`**: "So this move was worth: the points I just got, plus (a bit less than) the best I can do from here."
3. **Last line**: "Move my old score part of the way toward that target."

Example. The robot is on square 4 and moves right. It reaches the treasure, gets +10, game over. So `target = 10 + 0 = 10`. The old score was 0, `LEARNING_SPEED` is 0.5, so the new score is `0 + 0.5 × (10 - 0) = 5`. Next time it does the same, it goes from 5 to 7.5, then 8.75... getting closer to 10.

Now the clever part. Later, the robot is on square 3 and moves right to square 4. It gets -1 for that step, but square 4 already has a good "right" score! So square 3's "right" score goes up too. **The good news spreads backwards**, one square at a time, until even square 0 knows "go right".

`FUTURE_CARE = 0.9` means "a reward later is worth 90% of a reward now". That's why the scores in the table get smaller the further you are from the treasure.

### Part 5: Playing many games

```python
for game in range(2, 32):
    steps = play_one_game(explore_chance=0.2)
```

Play 30 games. After each step, `learn()` updates the table. That's training. There is nothing more to it.

---

## Step 6: Run it

```bash
cd games-01-treasure-robot
python 01_treasure_robot.py
```

**Real output:**

```
=== Game 1: the robot knows nothing yet ===
R . . . . T 
R . . . . T 
. R . . . T 
. . R . . T 
. R . . . T 
R . . . . T 
. R . . . T 
R . . . . T 
. R . . . T 
R . . . . T 
R . . . . T 
R . . . . T 
R . . . . T 
. R . . . T 
. . R . . T 
. R . . . T 
. . R . . T 
. . . R . T 
. . R . . T 
. . . R . T 
. . . . R T 
. . . R . T 
. . . . R T 
. . . . . R 
Took 23 steps

=== Training: 30 more games ===
Game 2 took 11 steps
Game 3 took 7 steps
Game 4 took 10 steps
Game 5 took 7 steps
Game 6 took 5 steps
Game 10 took 9 steps
Game 15 took 7 steps
Game 20 took 5 steps
Game 25 took 9 steps
Game 30 took 5 steps

=== The robot's score table after training ===
square 0   left: 1.2   right: 3.1
square 1   left: 1.4   right: 4.6
square 2   left: 3.1   right: 6.2
square 3   left: 4.3   right: 8.0
square 4   left: 5.9   right: 10.0

=== Final game: no random moves, just what it learned ===
R . . . . T 
. R . . . T 
. . R . . T 
. . . R . T 
. . . . R T 
. . . . . R 
Took 5 steps (the fastest possible is 5)
```

What you're seeing:

- **Game 1**: the robot wanders around randomly. It bumps the wall a few times and takes 23 steps.
- **Training**: it quickly gets faster. Some games are still slow (like game 25 at 9 steps). That's the 20% random exploring, not forgetting.
- **Score table**: on every square, "right" now has a higher score than "left". Nobody wrote "go right" anywhere. The robot worked it out.
- **Final game**: exploring turned off, 5 steps. Perfect.

**The key idea:** the AI is just a table of scores and a rule to nudge them after each move. Rewards teach it, not rules.

---

## Play with it (do these before the mini project)

Change one number, run again, and see what happens. Guess first, then check.

1. Start the robot in the middle: in `play_one_game`, change `position = 0` to `position = 3`. Does it still learn? How many steps is the final game now?
2. Set `LEARNING_SPEED = 0.05`. Does it learn faster or slower?
3. Set the step reward to `0` instead of `-1` (the `return position, -1, False` line). Look at the score table. Is the gap between left and right bigger or smaller now?
4. Delete `random.seed(1)`. Now every run is different. Run it 3 times.

---

## Mini project: "Lava Hallway" (`01_project.py`)

Make the hallway **10 squares**. Put the robot in the **middle** (square 5). Put **lava** on square 0 (lands there: **-10 points**, game over) and the **treasure** on square 9 (+10, game over). Train it and show the final game.

**Read the question first:**

1. What's the same as the example? (The score table, `pick_action`, `learn`, and the training loop.)
2. What's new? There are now **two** ways the game ends. Which function decides the reward and `game_over`? That's the only function with real changes.
3. Before running: what should the score table look like near the lava? Will "left" be high or low on square 1?

Answer those three questions before you type any code.

Tip: copy `01_treasure_robot.py` to `01_project.py` first. Change `NUM_SQUARES`, add a `LAVA = 0` line, and add one more `if` in `take_step`. Paste it here when it runs.

---

## Where this is going 🗺️

| Game | What the AI learns | New idea |
|---|---|---|
| **01 Treasure Robot** (this one) | Walk down a hallway | Rewards + score table (Q-learning) |
| 02 Maze Runner | Find a path in a 2D grid maze | More states, walls, bigger tables |
| 03 Snake / Catch | Play a small arcade game | When the table gets too big |
| 04 Tiny brain | Replace the table with a small neural network | Neural networks, finally |
| 05 Learn to walk | A stick figure learns to walk (Gymnasium) | Same idea, with real physics |
