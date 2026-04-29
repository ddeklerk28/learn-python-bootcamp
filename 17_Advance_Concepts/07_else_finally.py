try:
    a = 345 / 0

except Exception as e:
    print(e)

else:
    print("I'm in the else statement since no error occurred")

