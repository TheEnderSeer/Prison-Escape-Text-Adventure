# Ethan Allen

def command_interpreter(command): # Calls appropriate function based on command.
    global current_room
    if command[0] == 'go':
        move_rooms(command)  # Changes room if command is valid.
    elif command[0] == 'get':
        get_item(command)  # Adds item if command is valid.
    elif command == ['exit']:
        current_room = 'exit'  # Ends game.
        print('--------------------------------------------')
        print('Thank you for trying, goodbye.')
        print('--------------------------------------------')
    else:
        print('--------------------------------------------')
        print('Your command was invalid. Your command: "{}".'.format(user_command))
        print('Ensure your command begins with "go", or "get".')
        print('Ex. "go north", "get item".')
        print('--------------------------------------------')

def get_item(command): # Function to pick up items.
    item = ' '.join(command[1:])
    if 'item' in rooms[current_room]:
        if item == rooms[current_room]['item'] and item not in inventory: # Validates item for room and not already picked up.
            inventory.append(item)
            items_left = 6 - len(inventory)
            print('--------------------------------------------')
            print('Item picked up: {}'.format(item))
            print('Number of items left: {}'.format(items_left))
            print('Inventory:')
            print(inventory)
            print('--------------------------------------------')
        elif item in rooms[current_room]['item'] and item in inventory: # Confirms the item is already picked up.
            print('--------------------------------------------')
            print('You already picked up this item.')
            print('--------------------------------------------')
        else:
            print('--------------------------------------------')
            print('You find no such item.')
            print('Ensure spelling is correct and matches as its given in the summary.')
            print('--------------------------------------------')
    else:
        print('--------------------------------------------')
        print('This room has no items to pick up.')
        print('--------------------------------------------')

def move_rooms(command): # Function for moving between rooms.
    global current_room
    direction = command[1]
    if direction in rooms[current_room]: # Checks if direction is valid based on current room.
        current_room = rooms[current_room][direction]
        print('--------------------------------------------')
        print('Moving to {}...'.format(current_room))
        print('--------------------------------------------')

    elif direction in directions and direction not in rooms[current_room]: # Checks if direction is not valid for current room.
        print('--------------------------------------------')
        print('Ouch! You hit a wall.')
        print('--------------------------------------------')

    else:
        print('--------------------------------------------')
        print('Your direction was invalid. Your command: "{}"'.format(user_command))
        print('Ensure your command uses either "north", "east", "south", or "west".')
        print('Ex. "go north".')
        print('--------------------------------------------')

def status(): # Function for displaying status and commands.
    print('Current room: {}'.format(current_room))
    print(rooms[current_room]['desc'])
    print('Inventory:')
    print(inventory)
    print('Commands:')
    print('| Move: enter "go (north, east, south, or west)".')
    print('| Get Item: enter "get (item name)".')
    print('| Exit: enter "exit".')
    print('--------------------------------------------')

def introduction(): # Introduction function.
    print('Prison Escape Text Adventure')
    print()
    print("You are a prisoner,\n"
          "plotting your escape from a hellish prison ruled by a corrupt warden who thrives on cruelty.\n"
          "You must gather 6 essential tools hidden throughout the prison.\n"
          "Your final challenge: Confront the warden and end his reign of terror.")
    print('--------------------------------------------')

def ending(): # Function for determining game outcome.
    if len(inventory) < 6: # Not all items collected.
        print(rooms["Warden's Office"]['desc'])
        print('--------------------------------------------')
        print('You were ill prepared when you faced the warden.')
        print('This hell just got a whole lot worse now...')
        print('GAME OVER')
        print('--------------------------------------------')


    if len(inventory) == 6: # All items collected.
        print(rooms["Warden's Office"]['desc'])
        print('--------------------------------------------')
        print('You and the warden struggle for control over the situation.')
        print('With all your might and determination, you prevail over his wrath.')
        print('The deed is done, and you swiftly escape before the alarms ring.')
        print('Congratulations, you are free!')
        print('Thanks for playing, goodbye!')
        print('--------------------------------------------')

def main(): # Function for game loop.
    global user_command
    global has_run
    global last_room
    global current_room

    introduction()

    while current_room != 'exit': # Loop continues until an exit command is reached.
        if len(inventory) == 6 and has_run == False: # Directs player to finish the game when all items are collected.
            print('--------------------------------------------')
            print('* You have collected all the essential equipment for your escape!  *')
            print('* Now it is time to face the corrupt warden and end his tyranny... *')
            print('--------------------------------------------')
            has_run = True

        if last_room != current_room: # If player remains in room, do not redisplay status (prevent spam).
            status() # Displays status and commands.
            last_room = current_room

        user_command = input('Enter your command:\n').strip().lower()
        command = user_command.split()

        command_interpreter(command) # Resolves user input.

        if current_room == "Warden's Office": # Determines game outcome once the warden's office is reached.
            ending()
            current_room = 'exit'

rooms = {
        'Cell Block A': {
            'north': 'Workshop',
            'east': 'Reception',
            'south': 'Laundry',
            'west': 'Cell Block B',
            'desc': "| Cell Block A is the starting position of your escape plan.\n"
                    "| There isn't anything worth picking up around here,\n"
                    "| especially unwanted attention from any guards or inmates."
        },
        'Cell Block B': {
            'north': 'Maintenance',
            'east': 'Cell Block A',
            'south': 'Infirmary',
            'west': 'Cafeteria',
            'desc': "| Cell Block B, deeper within the prison, and worse for wear.\n"
                    "| You won't find anything but trouble around this block.\n"
                    "| Better watch your back while you're here."
        },
        'Maintenance': {
            'east': 'Workshop',
            'south': 'Cell Block B',
            'west': 'Kitchen',
            'item': 'flashlight',
            'desc': "| The maintenance room is dark and dingy. Clearly unmaintained.\n"
                    "| A couple mops, multipurpose sprays, not much.\n"
                    "| There is a small -flashlight- sitting on the shelf, could come in handy."
        },
        'Infirmary': {
            'north': 'Cell Block B',
            'east': 'Laundry',
            'west': 'Yard',
            'item': 'first aid kit',
            'desc': "| The infirmary, despite its only purpose, it doesn't provide much care.\n"
                    "| Inmates are plentiful with bruising and gashes.\n"
                    "| You could sneak into the back. A -first aid kit- would be a miracle."
        },
        'Cafeteria': {
            'north': 'Kitchen',
            'east': 'Cell Block B',
            'south': 'Yard',
            'desc': "| The cafeteria often doesn't have the seating for many prisoners.\n"
                    "| Is what they're serving really food anyway?.\n"
                    "| Not much to get here besides a potential stomach bug."
        },
        'Kitchen': {
            'east': 'Maintenance',
            'south': 'Cafeteria',
            'item': 'knife',
            'desc': "| The kitchen is infested with roaches, dirty dishes, and full of grime.\n"
                    "| There is some cookware, not enough for a variety of cooking methods.\n"
                    "| Though the -knife- left in the sink will prove to be useful."
        },
        'Workshop': {
            'south': 'Cell Block A',
            'west': 'Maintenance',
            'item': 'screwdriver',
            'desc': "| The workshop allows for inmates to complete some free labor during their stay.\n"
                    "| The tools around are fragile and unworthy of any purpose.\n"
                    "| But the community -screwdriver- should do the trick for any vents."
        },
        'Yard': {
            'north': 'Cafeteria',
            'east': 'Infirmary',
            'desc': "| Dead grass, mostly dirt and concrete, not much of a Yard.\n"
                    "| Nothing to entertain yourself with besides a couple broken down benches.\n"
                    "| And nothing useful to find here."
        },
        'Laundry': {
            'north': 'Cell Block A',
            'west': 'Infirmary',
            'item': 'guard uniform',
            'desc': "| Nothings getting washed properly in this laundry room.\n"
                    "| Heaps of clothing stained with blood and dirt lay waiting.\n"
                    "| Being the only washroom, you might find a -guard uniform-."
        },
        'Reception': {
            'south': 'Security Office',
            'west': 'Cell Block A',
            'desc': "| The front of the prison, welcome to your demise.\n"
                    "| It's ugly enough to deter any visitors, not that they accept any.\n"
                    "| Take a seat, that's all you'll find here."
        },
        'Security Office': {
            'north': 'Reception',
            'west': "Warden's Office",
            'item': 'access key',
            'desc': "| The security office, you can see the whole prison from this room.\n"
                    "| Don't wanna stay too long, any minute a guard might need a coffee.\n"
                    "| Better grab that -access key-, someone's getting fired for sure."

        },
        "Warden's Office": {
            'east': 'Security Office',
            'desc': "| As you enter the Warden's office, he looks up from his laptop surprised.\n"
                    "| Immediately he charges you with a grin on his face.\n"
                    "| It doesn't look like he's gonna go down easily."
        },
    }
current_room = 'Cell Block A'
last_room = ''
inventory = []
directions = ['north', 'east', 'south', 'west']
user_command = ''
has_run = False

main()