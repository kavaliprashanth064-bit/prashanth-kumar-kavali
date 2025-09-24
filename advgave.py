def play_game():
    # Ask for player name
    name = input("Welcome adventurer! What is your name? ")

    # Dictionary of locations and outcomes
    locations = {
        "forest": "You find a mysterious chest under a tree.",
        "cave": "A wild animal attacks you! You barely escape injured.",
        "river": "You find a boat and escape safely across the river."
    }

    # Keep asking until a valid choice is made
    choice = ""
    while choice not in locations:
        print("\nChoose your path:")
        for place in locations:
            print(f"- {place}")

        choice = input("\nWhere do you want to go? ").lower()

        if choice not in locations:
            print("❌ That’s not a valid location. Try again!")

    # Outcome for forest (extra decision)
    if choice == "forest":
        print("\n" + locations["forest"])
        options = ["open", "ignore"]

        decision = ""
        while decision not in options:
            decision = input("Do you want to 'open' the chest or 'ignore' it? ").lower()
            if decision not in options:
                print("❌ Invalid choice. Please type 'open' or 'ignore'.")

        if decision == "open":
            outcome = "You opened the chest and found GOLD!"
        else:
            outcome = "You ignored the chest and walked away safely."
    else:
        # For cave and river, just use dictionary outcome
        outcome = locations[choice]

    # Store summary in tuple
    summary = (name, choice, outcome)

    # Show summary
    print("\nAdventure Summary:")
    print(summary)


# Run the game
play_game()
