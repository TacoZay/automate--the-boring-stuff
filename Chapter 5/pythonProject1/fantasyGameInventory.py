inventory = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}

def displayInventory(inventory):
    total = 0
    print("Inventory: ")
    for item, amount in inventory.items():
        print(str(amount) +" " + item)
        total += amount

    print("Total number of items: "+str(total))

def addToInventory(inventory, addedItems):
    for item in addedItems:
        if item in inventory:
            inventory[item] += 1
        else:
            inventory[item] = 1

    return dict(inventory)




inv = {'gold coin': 42, 'rope': 1}
dragonLoot =['gold coin', 'dagger', 'gold coin', 'ruby']
inv = addToInventory(inv, dragonLoot)
displayInventory(inv)