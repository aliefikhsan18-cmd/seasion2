import random

player = input("Pilih (batu/gunting/kertas): ").lower()
computer = random.choice(["batu", "gunting", "kertas"])

print(f"Pemain: {player}, Komputer: {computer}")

if player == computer:
    print("SERI!")
elif (player == "batu" and computer == "gunting") or \
     (player == "gunting" and computer == "kertas") or \
     (player == "kertas" and computer == "batu"):
    print("PEMAIN MENANG!")
else:
    print("KOMPUTER MENANG!")