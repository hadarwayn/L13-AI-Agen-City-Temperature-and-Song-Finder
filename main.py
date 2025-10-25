import sys
from src.agent import run_agent

def main():
    """
    Entry point for the City Temperature and Song Finder agent.
    Interactive version: asks user for city and country.
    """
    print("\n🌤️  Welcome to the City Temperature & Song Finder!")
    print("---------------------------------------------------")

    city = input("Enter the name of the city (e.g., Berlin, Paris, בת ים): ").strip()
    if not city:
        print("You must enter a city name to continue.")
        sys.exit(1)

    country = input("Enter the country or state (e.g., Germany, Israel, USA): ").strip()
    if not country:
        print("You must enter the country to continue.")
        sys.exit(1)

    # Create a full, formatted location string
    full_location = f"{city}, {country}"

    # For display purposes, add RTL marker if Hebrew detected
    display_location = full_location
    if any('\u0590' <= c <= '\u05FF' for c in full_location):  # Hebrew Unicode range
        display_location = f"\u202B{full_location}\u202C"  # RTL embedding
    
    print(f"\nProcessing your request for: '{display_location}'\n")
    run_agent(full_location)  # Pass original string to agent

if __name__ == "__main__":
    main()
