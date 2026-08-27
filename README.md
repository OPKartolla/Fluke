# Fluke

The Fluke Simulator is an interactive command-line (CLI) tool that simulates probabilistic events and saves the entire history in a local database.

## Features

The interactive menu lets you choose from the following simulation options:
- **Coin Flipping**: Tosses a coin, returning Heads or Tails.
- **Dice Throwing**: Rolls a 34-sided die.
- **Aleatory Walk**: Simulates a random walk based on a user-defined size whose every step varies between 1 or -1.
- **Weighted Wheel**: Spins a wheel with custom options and weights — higher-weighted options are more likely to come up.
- **All at Once**: Runs all four simulators in a single pass.
- **Play in a Row**: Repeats a chosen simulator (Coin, Dice, or Wheel) several times in one execution.

## Requirements

Python 3.10 or newer.

## How to Run

Clone this repository or download the `fluke.py` file, open a terminal in the folder containing the file and run:
```bash
python fluke.py
```
## Technical Decisions

I decided to create the executions and results tables to link each run to its result. This is useful because events like Aleatory Walk or Play in a Row can generate multiple values in a single execution.