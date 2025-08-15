import pprint

##message will take in a string and send it to the for loop
message = ('It was a bright cold day in April, and the clocks were striking '+
           'thirteen.')

##this is a dictionary
count = {}

for character in message:
    count.setdefault(character, 0)
    count[character] = count[character] + 1

pprint.pprint(count)
