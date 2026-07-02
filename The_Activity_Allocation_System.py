# Activity Allocation System
filename = "activity_log.txt" #name of the file where all sessions get saved

#asks user their mood and returns it in lowercase
def get_mood():
    mood = input("Enter your mood (happy/sad/stressed/bored/energetic): ")
    mood = mood.lower()
    return mood

#asks the user how much free time they have
def get_free_time():
    time = input("Enter your free time (short/medium/long): ")
    time = time.lower()
    return time

#asks the user about the budget they have for the activity
def get_budget():
    budget = input("Enter your budget (low/medium/high): ")
    budget = budget.lower()
    return budget

#asks user the weather
def get_weather():
    weather = input("Enter the weather (sunny/rainy/cold/normal): ")
    weather = weather.lower()
    return weather

#asks user the friends
def get_friends():
    friends = input("How many friends are free? (1/2/group/none): ")
    friends = friends.lower()
    return friends

#asks the user what they want to do in free time like the main goal
def get_goal():
    goal = input("Enter your goal (fitness/learning/relaxation/productivity/none): ")
    goal = goal.lower()
    return goal

#aks the user there status
def get_status():
    status = input("What is your status? (student/professional/freelancer/unemployed/retired): ")
    status = status.lower()
    return status

# this function decides the activities list
def suggest_activities(mood, free_time, budget, weather, friends, goal, status):
    activities = []
    # mood based activities
    if mood == "happy":
        activities.append("Go for a bike ride")
        activities.append("Dance to your favourite songs")
        activities.append("Cook something new")
    elif mood == "sad":
        activities.append("Watch a comfort movie")
        activities.append("Talk to a close friend")
        activities.append("Write your feelings in a diary")
    elif mood == "stressed":
        activities.append("Do some deep breathing")
        activities.append("Take a short walk")
        activities.append("Listen to calm music")
    elif mood == "bored":
        activities.append("Try a new hobby")
        activities.append("Play a board game")
        activities.append("Explore a new place")
    elif mood == "energetic":
        activities.append("Go for a run")
        activities.append("Play a sport")
        activities.append("Do a workout")
    else:
        activities.append("Just relax for a while")

    # free time based activities
    if free_time == "short":
        activities.append("Do a quick 10 minute stretch")
    elif free_time == "long":
        activities.append("Plan a day trip")
        activities.append("Watch a full series")

    # budget based activities
    if budget == "low":
        activities.append("Have a picnic in a nearby park")
    elif budget == "high":
        activities.append("Go out for dinner")
        activities.append("Book a spa day")

    # weather based activities
    if weather == "rainy":
        activities.append("Read a book at home")
        activities.append("Do an indoor workout")
    elif weather == "sunny":
        activities.append("Go outside and get some sun")
    elif weather == "cold":
        activities.append("Drink something hot and relax indoors")

    # friends based activities
    if friends == "1":
        activities.append("Catch up with one friend")
    elif friends == "2":
        activities.append("Hang out with your two friends")
    elif friends == "group":
        activities.append("Plan a group outing")
        activities.append("Organize a game night")
    else:
        activities.append("Do some self care alone")

    # goal based activities
    if goal == "fitness":
        activities.append("Do a home workout")
    elif goal == "learning":
        activities.append("Watch a tutorial online")
    elif goal == "relaxation":
        activities.append("Try meditation")
    elif goal == "productivity":
        activities.append("Make a to-do list")

    # status based activities
    if status == "student":
        activities.append("Revise your notes")
    elif status == "professional":
        activities.append("Plan tomorrow's work")
    elif status == "freelancer":
        activities.append("Check messages from clients")
    elif status == "unemployed":
        activities.append("Work on your resume")
        activities.append("Search for job openings")
    elif status == "retired":
        activities.append("Enjoy a peaceful hobby")

    # removing duplicate activities (basic way, no set())
    final_activities = []
    for item in activities:
        if item not in final_activities:
            final_activities.append(item)

    return final_activities

#prints the final list of activites in a numbered format
def show_activities(activities):
    print("\nHere are some activities you can do:")
    i = 1
    for item in activities:
        print(str(i) + ". " + item)
        i = i + 1

#saves the sesssion details in a text file
# saves the session details in a text file
def save_data(mood, free_time, budget, weather, friends, goal, status, activities):
    file = open(filename, "a")
    file.write("----- New Entry -----\n")
    file.write("Mood: " + mood + "\n")
    file.write("Free Time: " + free_time + "\n")
    file.write("Budget: " + budget + "\n")
    file.write("Weather: " + weather + "\n")
    file.write("Friends Free: " + friends + "\n")
    file.write("Goal: " + goal + "\n")
    file.write("Status: " + status + "\n")
    file.write("Activities Suggested:\n")
    for item in activities:
        file.write("- " + item + "\n")
    file.write("\n")
    file.close()


# shows old entries from the file
def show_history():
    try:
        file = open(filename, "r")
        data = file.read()
        file.close()
        if data == "":
            print("No history yet.")
        else:
            print("\n----- Past History -----")
            print(data)
    except:
        print("No history file found yet.")

#this is where the program actually starts
def main():
    print("===== Activity Allocation System =====")
    print("1. Get Activity Suggestions")
    print("2. Show History")
    print("3. Exit")
    print("(Friends options: 1 / 2 / group / none)")
    print("(Status options: student / professional / freelancer / unemployed / retired)")

    choice = input("Enter your choice: ")

    if choice == "1":
        mood = get_mood()
        free_time = get_free_time()
        budget = get_budget()
        weather = get_weather()
        friends = get_friends()
        goal = get_goal()
        status = get_status()

        result = suggest_activities(mood, free_time, budget, weather, friends, goal, status)
        show_activities(result)
        save_data(mood, free_time, budget, weather, friends, goal, status, result)
        print("\nYour session has been saved!")

    elif choice == "2":
        show_history()

    elif choice == "3":
        print("Goodbye!")

    else:
        print("Invalid choice, please run the program again.")

#calling main() so the program runs when this file is executed
main()