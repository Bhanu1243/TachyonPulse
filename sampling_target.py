import os
import time

def calculate_data():
    total = 0
    for i in range(100000):
        total += i
    return total

print("TachyonPulse Sampling Target")
print("PID:", os.getpid())
print("Application running...")

while True:
    calculate_data()
    time.sleep(0.01)