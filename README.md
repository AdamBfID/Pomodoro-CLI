# Pomodoro Timer

A simple command-line Pomodoro timer with visual progress bars to help you stay focused and productive.

## What is the Pomodoro Technique?

The Pomodoro Technique is a time management method that uses a timer to break work into focused intervals (traditionally 25 minutes), separated by short breaks. This helps maintain concentration and prevents burnout.

## Features

- Customizable work and break durations
- Visual progress bars using tqdm
- Multiple pomodoro cycles
- Easy command-line interface
- Graceful interruption with Ctrl+C

## Requirements

- Python 3.6 or higher
- tqdm library

## Installation

1. Make sure you have Python 3 installed:
```bash
python3 --version
```

2. Install the required tqdm library:
```bash
pip install tqdm
```

3. Save the script as `pomodoro.py` and make it executable (optional):
```bash
chmod +x pomodoro.py
```

## Usage

### Basic Usage (Default Settings)

Run with default settings (25 min work, 5 min break, 4 cycles):
```bash
python3 pomodoro.py
```

### Custom Settings

Customize work time, break time, and number of cycles:
```bash
python3 pomodoro.py [work_minutes] [break_minutes] [cycles]
```

### Examples

**Standard Pomodoro** (25 min work, 5 min break, 4 cycles):
```bash
python3 pomodoro.py 25 5 4
```

**Short sessions** (15 min work, 3 min break, 6 cycles):
```bash
python3 pomodoro.py 15 3 6
```

**Long focus sessions** (50 min work, 10 min break, 2 cycles):
```bash
python3 pomodoro.py 50 10 2
```

**Quick test** (1 min work, 1 min break, 2 cycles):
```bash
python3 pomodoro.py 1 1 2
```

## How It Works

1. The timer starts a work session with a progress bar
2. When work time completes, you get a break
3. This cycle repeats for the specified number of times
4. After the last work session, no break is given
5. Press `Ctrl+C` at any time to stop the timer

## Output Example

```
==================================================
POMODORO TIMER
==================================================
Work: 25 min | Break: 5 min | Cycles: 4
Press Ctrl+C to stop at any time
==================================================

Pomodoro 1/4 - Work Time!
Focus for 25 minutes...

Working: 100%|████████████████████| 1500/1500s
✓ Work session complete!

☺ Break Time! Rest for 5 minutes...

Break: 100%|████████████████████| 300/300s
𐄂 Break over! Get ready for the next session.
```

## Tips for Effective Use

- Find a quiet workspace before starting
- Turn off notifications on your devices
- Have a clear task or goal for each pomodoro
- Use breaks to stretch, hydrate, or rest your eyes
- After 4 pomodoros, take a longer break (15-30 minutes)

## Stopping the Timer

Press `Ctrl+C` at any time to stop the timer gracefully. The script will display a friendly goodbye message and exit cleanly.

## License

This is free and open-source software. Feel free to modify and distribute as needed.

## Contributing

Suggestions and improvements are welcome! Some ideas for enhancement:
- Sound notifications when sessions complete
- Desktop notifications
- Session statistics and logging
- Customizable long break after completing all cycles

---

Happy productivity! 🍅✨
