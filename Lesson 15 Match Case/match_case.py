# 🎯 Challenge: Write a match-case that checks the variable day for:

# "Monday" → print "Start of the week!"
# "Friday" → print "Almost weekend!"
# "Saturday" or "Sunday" → print "It’s the weekend!"
# Anything else → print "Just another day."

day = input("Enter the day of the week: ").title()
match day:
    case "Monday":
        print("Start of the week!")
    case "Friday":
        print("Almost weekend!")                
    case "Saturday" | "Sunday":
        print("It’s the weekend!")
    case _:
        print("Just another day.")