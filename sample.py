import time

print("Starting Python Program...")

total = 0

for i in range(1000000):
    total += i

time.sleep(1)

print("Program Completed!")
print("Total:", total)