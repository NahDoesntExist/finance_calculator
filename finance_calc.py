"""
Finance Calculator
Ethan Brown, 03/30/26
Calculates finance based on defined values. Includes options to include or
exclude 10% tithing deduction, as well as what percent of remainders are
added to savings and spending.
V 1.0.0
"""
import math
total = float(input("How much did you earn? "))
percent = float(input("What percentage of your paycheck would you like to go into savings? "))
apply_tithing = input("Would you like to apply tithing? (True/False) ")
if apply_tithing == "true":
    apply_tithing = True
elif apply_tithing == "false":
    apply_tithing = False
else:
    print("Error. Failed to apply T/F to apply_tithing")
percent = percent / 100
remainder = 0
def tithing():
    global remainder
    global tithing
    tithing = total * .1
    remainder = total - tithing
    return remainder, tithing
def savings():
    global savings
    global spending
    global percent
    savings = remainder * percent
    percent = 1 - percent
    spending = remainder * percent
    return savings, spending
if apply_tithing == True:
    tithing()
    savings()
elif apply_tithing == False:
    remainder = total
    tithing = 0
    savings()
else:
    print("Error. T/F if elif failed.")
print(f"You earned ${total} amount this paycheck. ${tithing} needs to go into tithing, with ${remainder} remaining, with ${savings} going into savings and ${spending} going into spending at {percent * 100}% into spending.")