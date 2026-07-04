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