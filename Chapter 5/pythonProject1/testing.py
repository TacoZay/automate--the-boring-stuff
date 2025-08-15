# for loops = execute a block of code a fixed number of times
#           You can iterate over a range, string, sequence, etc.

for x in range(1,11):
    print(x)

print('Happy NEW YEAR!')

# when you iterate over a string with a for loop, all the characters are supposedly being selected
credit_card = "1234-5678-9012-3456"

for x in credit_card:
    print(x)

my_string = 'hello'
# Loop with index using enumerate():
for index, char in enumerate(my_string):
    print(f"Character '{char}' at index {index}")