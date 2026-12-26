#Step -1: Name and eligibility

name = "Ash"
Hours_per_day = 5
eligible = True

print(name, "will study for GSoC,", Hours_per_day,"Hours a day.","Eligible:",eligible)


#Step -2: Tools

Tools = ["python", "Git", "pytest", "GitHub"]

for tool in Tools:
    print(tool.upper())


#Step -3: Dictionaries

plan = {
    "Org": "TBD",
    "Hours per day": 5,
    "ready": False 
    }

plan["ready"] = True
print(plan)


#Step -4: Functions

def calc_weekly_hours(daily_hours):
    return daily_hours * 7

weekly = calc_weekly_hours(Hours_per_day)
print("Weekly:", weekly)


#Step -5: reading files (part of file handeling)

with open("notes.txt", "r", encoding ="utf-8")as file:
    lines = file.readlines()
print("Lines count:", len(lines))

for line in lines:
    print(line.strip())


#Step -6: Error handling

raw_hours= "5"

try:
    parsed_hours = int(raw_hours)
    print("parsed Hours:", parsed_hours)
except ValueError:
    print("That wasn't a valid number. Please enter a valid number.")