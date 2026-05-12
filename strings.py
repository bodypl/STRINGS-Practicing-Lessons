# stuff
import time
line = "-----------------------------"

# welcome screen
print("hello! i am just trying to use the new String skills (indexing,slicing,stopping-index) that i'm learning rn.")
print("so enjoy. (by bodypl)")
print(line)

# create your string
time.sleep(1)
string = input("create your own string here: ")

# options
print(line)
print("CHOOSE ONE")
print("[1] print the string you entered.")
print("[2] print the letter from the String you entered. (INDEXING)")
print("[3] print the string you entered, starting from the number you specify. (SLICING)")
print("[4] print the string you entered up to the specified number of times. (STOPPING INDEX)")
choose = int(input("type your option [example: 1]: "))

if choose == 1:
    print(line)
    print("Output:", string)
elif choose == 2:
    print(line)
    x = int(input("choose a number for print: "))
    print(line)
    print("Output:", string[x])
elif choose == 3:
    print(line)
    x = int(input("choose a number to start from: "))
    print(line)
    print("Output:", string[x:])
elif choose == 4:
    print(line)
    x = int(input("choose a number to count to:"))
    print(line)
    print("Output:", string[:x])
else:
    print(line)
    print("Failed to understand your request.")
