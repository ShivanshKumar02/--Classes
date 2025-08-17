for i in range(5):
    if i == 2:
        break      # Loop stops completely when i == 2
    print("break example:", i)

for i in range(5):
    if i == 2:
        continue   # Skips printing for i == 2
    print("continue example:", i)

for i in range(5):
    if i == 2:
        pass       # Does nothing, loop continues normally
    print("pass example:", i)