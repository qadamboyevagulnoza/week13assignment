import requests
import json

url = "https://uselessfacts.jsph.pl/random.json?language=en"

try:
    n = int(input("Enter number of facts: "))
except ValueError:
    print("Please enter a number.")
    exit()

facts = []

for i in range(n):
    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            facts.append(data["text"])
        else:
            print("Problem with API:", response.status_code)

    except requests.exceptions.RequestException:
        print("Internet connection error.")

if len(facts) == 0:
    print("No data received.")
    exit()

longest = ""
max_words = 0

for f in facts:
    count = len(f.split())
    if count > max_words:
        max_words = count
        longest = f

print("\nUSELESS FACTS\n")

for i in range(len(facts)):
    print(str(i + 1) + ".", facts[i], "\n")

print("Longest fact:")
print(longest)
print("Words:", max_words)

try:
    file = open("facts.txt", "w", encoding="utf-8")
    for f in facts:
        file.write(f + "\n")
    file.close()
    print("\nSaved to facts.txt")
except IOError:
    print("File error.")
