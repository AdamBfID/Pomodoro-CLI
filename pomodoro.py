#!/usr/bin/env python3
import time
import sys
from tqdm import tqdm

def pomodoro_timer(work_minutes=25, break_minutes=5, cycles=4):
    """
    Pomodoro timer with tqdm progress bar
    
    Args:
        work_minutes: Work session duration in minutes (default: 25)
        break_minutes: Break duration in minutes (default: 5)
        cycles: Number of pomodoro cycles (default: 4)
    """
    
    for cycle in range(1, cycles + 1):
        # Work session
        print(f"\n🍅 Pomodoro {cycle}/{cycles} - Work Time!")
        print(f"Focus for {work_minutes} minutes...\n")
        
        total_seconds = work_minutes * 60
        with tqdm(total=total_seconds, desc="Working", unit="s", 
                  bar_format="{desc}: {percentage:3.0f}%|{bar}| {n_fmt}/{total_fmt}s") as pbar:
            for _ in range(total_seconds):
                time.sleep(1)
                pbar.update(1)
        
        print("✅ Work session complete!\n")
        
        # Break (skip after last cycle)
        if cycle < cycles:
            print(f"☕ Break Time! Rest for {break_minutes} minutes...\n")
            
            total_seconds = break_minutes * 60
            with tqdm(total=total_seconds, desc="Break", unit="s",
                      bar_format="{desc}: {percentage:3.0f}%|{bar}| {n_fmt}/{total_fmt}s",
                      colour="green") as pbar:
                for _ in range(total_seconds):
                    time.sleep(1)
                    pbar.update(1)
            
            print("🔔 Break over! Get ready for the next session.\n")
    
    print("🎉 All Pomodoro cycles complete! Great work!")

if __name__ == "__main__":
    try:
        # Default values
        work = 25
        break_time = 5
        cycles = 4
        
        # Parse command line arguments
        if len(sys.argv) > 1:
            work = int(sys.argv[1])
        if len(sys.argv) > 2:
            break_time = int(sys.argv[2])
        if len(sys.argv) > 3:
            cycles = int(sys.argv[3])
        
        print("=" * 50)
        print("🍅 POMODORO TIMER")
        print("=" * 50)
        print(f"Work: {work} min | Break: {break_time} min | Cycles: {cycles}")
        print("Press Ctrl+C to stop at any time")
        print("=" * 50)
        
        pomodoro_timer(work, break_time, cycles)
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Timer stopped. See you next time!")
        sys.exit(0)
    except ValueError:
        print("Usage: python pomodoro.py [work_minutes] [break_minutes] [cycles]")
        print("Example: python pomodoro.py 25 5 4")
        sys.exit(1)
