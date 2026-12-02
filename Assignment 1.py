# Simple Reflex Agent for Vacuum Cleaner

def reflex_agent(location, status):
    if status == "Dirty":
        return "Suck"
    elif location == "Room A":
        return "Move Right"
    else:
        return "Move Left"


# Initial state of rooms
rooms = {
    "Room A": "Dirty",
    "Room B": "Dirty"
}

# Vacuum starts from Room A
location = "Room A"

print("===== Initial State =====")
print(rooms)

while True:

    # Get current room status
    status = rooms[location]

    # Decide action
    action = reflex_agent(location, status)

    print("\nCurrent Location :", location)
    print("Room Status      :", status)
    print("Agent Action     :", action)

    # Perform action
    if action == "Suck":
        rooms[location] = "Clean"

    elif action == "Move Right":
        location = "Room B"

    elif action == "Move Left":
        location = "Room A"

    # Stop if both rooms are clean
    if rooms["Room A"] == "Clean" and rooms["Room B"] == "Clean":
        print("\nBoth rooms are clean.")
        break

print("\n===== Final State =====")
print(rooms)