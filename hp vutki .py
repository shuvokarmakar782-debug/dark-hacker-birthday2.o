import time
import sys
import random

def type_text(text, delay=0.05):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Dark hacker intro
type_text(">>> Establishing secure connection...", 0.06)
time.sleep(1)

type_text(">>> Injecting malicious payload ███▒▒▒▒▒▒ 47%", 0.06)
time.sleep(1)

type_text(">>> Firewall breached ✔", 0.05)
time.sleep(0.8)

type_text("\n[!] WARNING: Unauthorized access detected\n", 0.07)
time.sleep(1)

# Fake scan
type_text("Scanning target profile...\n", 0.05)
for i in range(5):
    type_text(f"[+] Accessing memory_block_{random.randint(1000,9999)}")
    time.sleep(0.4)

time.sleep(1)
type_text("\nDecrypting emotional data...", 0.06)
time.sleep(1.5)

# Name input
name = input("\nEnter your name to unlock data: ")

type_text("\nVerifying identity...")
time.sleep(1)

type_text("\n██████████████████████████")
type_text("ACCESS MODE: DANGEROUS ❤️‍🔥")
type_text("██████████████████████████\n")
time.sleep(1)

# Romantic dangerous reveal
message = f"""
Hey {name},

I hacked systems,
I broke firewalls,
I crossed every limit…

But the most dangerous thing I did,
was falling for your smile 💔

🎂 Happy Birthday 🎂

You are not just a name in my system,
You are the only file
I never want to delete ❤️

— End of Breach —
"""

for ch in message:
    print(ch, end='', flush=True)
    time.sleep(0.045)

type_text("\n\n[ SYSTEM STATUS ]")
type_text(">> Heart compromised.")
type_text(">> Control lost.")
type_text(">> Logging out...\n")