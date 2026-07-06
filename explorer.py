import csv

scientists = []

with open("scientists.csv", mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        scientists.append(row)

print(f"Loaded {len(scientists)} scientists.\n")

for person in scientists:
    print(f"{person['Name']} ({person['Country']}) - {person['Law_or_Discovery']}, {person['Field']}, {person['Year']}")

print("\n--- Search ---")
search_term = input("Enter a field to filter by (Physics/Chemistry), or press Enter to skip: ")

if search_term:
    filtered = [s for s in scientists if s["Field"].lower() == search_term.lower()]
    print(f"\nFound {len(filtered)} scientist(s) in {search_term}:\n")
    for person in filtered:
        print(f"{person['Name']} - {person['Law_or_Discovery']} ({person['Year']})")
print("\n--- Search by Name ---")
name_term = input("Enter a scientist's name to search, or press Enter to skip: ")

if name_term:
    matches = [s for s in scientists if name_term.lower() in s["Name"].lower()]
    if matches:
        for person in matches:
            print(f"\n{person['Name']} ({person['Country']})")
            print(f"Discovery: {person['Law_or_Discovery']}")
            print(f"Field: {person['Field']}, Year: {person['Year']}")
    else:
        print("No scientist found with that name.")

print("\n--- Sort by Year ---")
sort_order = input("Sort scientists by year? Enter 'a' for ascending, 'd' for descending, or press Enter to skip: ")

if sort_order:
    descending = sort_order.lower().startswith("d")
    ordered = sorted(scientists, key=lambda s: int(s["Year"]), reverse=descending)
    direction = "descending" if descending else "ascending"
    print(f"\nScientists sorted by year ({direction}):\n")
    for person in ordered:
        print(f"{person['Year']} - {person['Name']} ({person['Country']}) - {person['Law_or_Discovery']}, {person['Field']}")