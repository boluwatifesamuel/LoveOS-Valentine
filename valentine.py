import os
import sys
import time
import random
import threading

try:
    import pygame
except ImportError:
    print("Install pygame for music: pip install pygame")
    pygame = None

# Clear terminal
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Typing effect
def type_writer(text, speed=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

# ASCII heart
def show_heart():
    heart = r"""
        ******       ******
      **********   **********
    ************* *************
   ********************************
   ********************************
    ******************************
      **************************
        **********************
          ******************
            **************
              **********
                ******
                  **
    """
    print(heart)

# Fireworks animation
def fireworks():
    colors = ['*', '+', 'x', 'o', '@']
    for _ in range(10):
        line = ''.join(random.choice(colors + [' ']*10) for _ in range(50))
        print(line)
        time.sleep(0.1)

# Falling hearts animation
def falling_hearts():
    heart = "❤️"
    width = 50
    for _ in range(15):
        line = [' ']*width
        line[random.randint(0, width-1)] = heart
        print(''.join(line))
        time.sleep(0.2)

# Start music immediately
def start_music():
    if pygame:
        pygame.mixer.init()
        pygame.mixer.music.load("music.mp3")
        pygame.mixer.music.play(-1)  # loop forever

# Funny rejection lines with Ghana flavor
funny_lines = [
    "Please Ifemi… just accept 😏",
    "I know you love me, don't play with my heart 💔",
    "This is destiny, just say yes ❤️",
    "LoveOS insists you try again 😎",
    "Come on… it’s for science! 💌",
    "Your heart is under algorithmic surveillance 👀",
    "Even from Ghana, I can feel your vibes 🌍💖",
    "No jollof is worth saying no 😋🍲",
    "Don't make me fly all the way from Utah to Ghana ✈️❤️",
    "Ifemi, the algorithm says yes is the only option 😏",
]

# Main Valentine program
def main():
    clear()

    # Start music in background thread
    if pygame:
        music_thread = threading.Thread(target=start_music)
        music_thread.daemon = True
        music_thread.start()

    # Dramatic startup text
    type_writer("Booting LoveOS 2.0...")
    time.sleep(1)
    type_writer("Initializing Valentine Protocol...")
    time.sleep(1)
    type_writer("Scanning heart database...")
    time.sleep(1)
    type_writer("Running compatibility algorithm...")
    time.sleep(2)

    clear()
    show_heart()
    type_writer("\nThis is destiny.")

    # Loop until yes
    while True:
        answer = input("\nWill you be my Valentine? (yes/no): ")
        if answer.lower() in ["yes", "y"]:
            clear()
            show_heart()
            type_writer("\n💕 CONNECTION ESTABLISHED 💕")
            type_writer("You just upgraded my life to Premium Edition.")
            type_writer("Valentine's Date Successfully Scheduled 😎❤️\n")
            # Fireworks + falling hearts
            for _ in range(3):
                fireworks()
            for _ in range(3):
                falling_hearts()
            break
        else:
            # Show a random funny line
            line = random.choice(funny_lines)
            type_writer(f"\n{line}\n")

if __name__ == "__main__":
    main()
