
import time
import sys
import os
import random

# Colors
C1 = '\033[38;5;147m'
C2 = '\033[38;5;175m'
C3 = '\033[38;5;180m'
C4 = '\033[38;5;168m'
C5 = '\033[38;5;201m'
FAINT = '\033[38;5;250m'
BOLD = '\033[1m'
RESET = '\033[0m'


# Right side spacing
INDENT = " " * 15

LYRICS = [
    ("Main agar...✦", C1),
    ("kitabon se chura ke laaun qayade...❀", C2),
    ("Hisabon se chura ke laaun faayde...✦", C3),
    ("Naa puri ho sakegi unse magar...❀", C4),
    ("teri kami...❀", C5),
]

def aesthetic_typing(text, color, speed=0.065):
    sys.stdout.write(INDENT)
    sys.stdout.flush()

    for char in text:
        sys.stdout.write(f"{BOLD}{color}{char}{RESET}")
        sys.stdout.flush()
        time.sleep(speed + random.uniform(0, 0.02))
    print()

def run_salman_code():
    os.system('cls' if os.name == 'nt' else 'clear')

    print(f"{INDENT}{FAINT}╭───────────────────╮{RESET}")
    print(f"{INDENT}{C3}│  python × Salman  │{RESET}")
    print(f"{INDENT}{FAINT}╰───────────────────╯{RESET}")
    print()
    time.sleep(1.1)

    for line, color in LYRICS:
        aesthetic_typing(line, color)
        time.sleep(1.5)

    print(f"\n{INDENT}{FAINT}─────────────────────────────{RESET}")
    print(f"{INDENT}{C4}coded with feelings 🖤{RESET}")

if __name__ == "__main__":
    run_salman_code()
