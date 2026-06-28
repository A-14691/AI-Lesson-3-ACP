
import re
import random
from colorama import Fore, init
from typing import Dict, List, Optional

init(autoreset=True)

# Constants
DESTINATIONS: Dict[str, List[str]] = {
    "beaches": ["Bali", "Maldives", "Phuket", "Maldives", "Caribbean"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas", "Andes"],
    "cities": ["Tokyo", "Paris", "New York", "London", "Singapore"]
}

JOKES: List[str] = [
    "Why don't programmers like nature? It has too many bugs.",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel hot? Because they are always in a 'sweat' spot!",
]

PACKING_TIPS: List[str] = [
    "Clothes suitable for the weather",
    "Bring chargers/adapters for your devices",
    "Check the weather forecast",
    "Don't forget your travel documents and ID"
]


def normalize_input(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend() -> None:
    while True:
        print(Fore.CYAN + "TravelBot: Beaches, mountains, or cities? Where would you like to go?")
        preference = input(Fore.YELLOW + "You: ")
        preference = normalize_input(preference)

        if preference not in DESTINATIONS:
            print(Fore.RED + "TravelBot: Sorry, I don't have that type of destination.")
            continue

        # Suggest a single destination and ask for confirmation
        suggestion = random.choice(DESTINATIONS[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = normalize_input(input(Fore.YELLOW + "You: "))

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}! 🌍")
            break
        elif answer == "no":
            print(Fore.CYAN + "TravelBot: No worries! Let me suggest something else.\n")
            # loop continues to provide another single suggestion
        else:
            print(Fore.YELLOW + "TravelBot: I didn't quite get that. Let me try again.\n")

def packing_tips() -> None:
    """
    Provide packing tips based on trip duration and location.
    Validates numeric input for trip duration.
    """
    print(Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    
    if not location:
        print(Fore.RED + "TravelBot: Please provide a valid destination.")
        return
    
    print(Fore.CYAN + "TravelBot: How many days will you be staying?")
    
    days: Optional[int] = None
    while days is None:
        try:
            days_input = input(Fore.YELLOW + "You: ").strip()
            days = int(days_input)
            if days <= 0:
                print(Fore.YELLOW + "TravelBot: Please enter a positive number of days.")
                days = None
        except ValueError:
            print(Fore.YELLOW + "TravelBot: Please enter a valid number.")

    print(Fore.GREEN + f"TravelBot: For a {days}-day trip to {location}, I recommend packing:")
    for tip in PACKING_TIPS:
        print(Fore.GREEN + f"- {tip}")
    print()

def tell_joke() -> None:
    """Tell a random travel-related joke to the user."""
    print(Fore.YELLOW + f"TravelBot: Here's a joke for you: {random.choice(JOKES)}\n")


def show_help() -> None:
    """Display available commands and features."""
    print(Fore.MAGENTA + "\n" + "="*50)
    print(Fore.MAGENTA + "I can help you with:")
    print(Fore.CYAN + "- Recommend travel destinations (type 'recommend' or 'suggest')")
    print(Fore.CYAN + "- Give packing tips (type 'packing tips' or 'pack')")
    print(Fore.CYAN + "- Tell a joke (type 'joke' or 'funny')")
    print(Fore.CYAN + "- Show this help (type 'help')")
    print(Fore.CYAN + "- Exit the chat (type 'exit' or 'bye')")
    print(Fore.MAGENTA + "="*50 + "\n")

def process_command(command: str) -> bool:
    """
    Process user commands and execute corresponding functions.
    
    Args:
        command: Normalized user input command
        
    Returns:
        False if user wants to exit, True otherwise
    """
    if "recommend" in command or "suggest" in command:
        recommend()
    elif "pack" in command or "packing" in command:
        packing_tips()
    elif "joke" in command or "funny" in command:
        tell_joke()
    elif "help" in command:
        show_help()
    elif "exit" in command or "bye" in command:
        print(Fore.CYAN + "TravelBot: Safe travels! Goodbye! ✈️\n")
        return False
    else:
        print(Fore.YELLOW + "TravelBot: I didn't understand that. Type 'help' for available commands.\n")
    return True


def chat() -> None:
    """
    Main chat function that runs the TravelBot conversation loop.
    Greets the user, shows help, and processes commands until exit.
    """
    print(Fore.CYAN + "\n" + "="*50)
    print(Fore.CYAN + "Welcome to TravelBot! 🌍")
    print(Fore.CYAN + "="*50)
    
    try:
        name = input(Fore.YELLOW + "What's your name? ").strip()
        if not name:
            name = "Traveler"
        print(Fore.GREEN + f"Nice to meet you, {name}! Let's plan your next adventure.\n")
    except EOFError:
        print(Fore.RED + "\nTravelBot: Goodbye!")
        return

    show_help()

    while True:
        try:
            user_input = input(Fore.YELLOW + f"{name}: ").strip()
            if not user_input:
                continue
                
            user_input = normalize_input(user_input)
            
            if not process_command(user_input):
                break
        except KeyboardInterrupt:
            print(Fore.CYAN + "\n\nTravelBot: Safe travels! Goodbye! ✈️\n")
            break
        except EOFError:
            print(Fore.CYAN + "\n\nTravelBot: Goodbye! ✈️\n")
            break

if __name__ == "__main__":
    """Run the TravelBot chatbot."""
    try:
        chat()
    except Exception as e:
        print(Fore.RED + f"An error occurred: {e}")
