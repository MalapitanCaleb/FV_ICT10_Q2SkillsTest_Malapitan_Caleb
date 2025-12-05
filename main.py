from pyscript import document, display

# dict of clubs
clubs = {
    "Math": {
        "Name": "Math Guild (OMG)",
        "Description": "A club for students who love mathematics, problem-solving, and competitions.",
        "Meeting Time": "Monday 02:30- 03:00 PM",
        "Location": "Room 404",
        "Club Moderator": "Mr. Gabuya",
        "Number of Members": 25
    },
    "SS": {
        "Name": "Social Science Club",
        "Description": "A club that explores history, culture, and societal issues.",
        "Meeting Time": "Tuesday 03:00 - 4:00 PM",
        "Location": "Room 409",
        "Club Moderator": "Mr. Lim",
        "Number of Members": 30
    },
    "Glee": {
        "Name": "Glee Club",
        "Description": "A singing and performance group open to all music lovers.",
        "Meeting Time": "Monday 03:00- 05:00 PM",
        "Location": "HS Music Room",
        "Club Moderator": "Mr. Martin",
        "Number of Members": 30
    },
    "Dance": {
        "Name": "Dance Club",
        "Description": "A group dedicated to practicing and performing various dance styles.",
        "Meeting Time": "Tuesday 03:00 - 05:00 PM",
        "Location": "Teatro Preciosa",
        "Club Moderator": "Ms. Cases",
        "Number of Members": 22
    },
    "vb": {
        "Name": "Volleyball Team",
        "Description": "A sports club focusing on volleyball skills and competitions.",
        "Meeting Time": "Wednesday 03:00 - 04:00 PM",
        "Location": "Quadrangle",
        "Club Moderator": "Sir Ruiz",
        "Number of Members": 15
    },
    "bb": {
        "Name": "Basketball Team",
        "Description": "A competitive team for aspiring basketball players.",
        "Meeting Time": "Monday 03:00 - 04:00 PM",
        "Location": "Quadrangle",
        "Club Moderator": "Sir Ruiz",
        "Number of Members": 20
    },
    "sci": {
        "Name": "Science Club",
        "Description": "A club for experiments, research, and science competitions.",
        "Meeting Time": "Tuesday  03:00 - 04:00 PM ",
        "Location": "Room 404",
        "Club Moderator": "Ms Maramag",
        "Number of Members": 28
    },
    "march": {
        "Name": "Marching Band",
        "Description": "A musical performance group that plays in events and school activities.",
        "Meeting Time": "Tuesday and Wednesday 03:00-4:30 PM",
        "Location": "Band room",
        "Club Moderator": "Mr. Alumno",
        "Number of Members": 35
    },
    "com": {
        "Name": "Communication Arts Club",
        "Description": "A club for students interested in writing, speech, and media arts.",
        "Meeting Time": "Wednesday 03:00 - 04:00 PM, Friday 03:00 - 04:00 PM",
        "Location": "Room 406",
        "Club Moderator": "Ms. Yannis",
        "Number of Members": 17
    },
    "coc": {
        "Name": "COCC",
        "Description": "A leadership and discipline-focused cadet corps group.",
        "Meeting Time": "Wednesday 02:30 -04:30 PM",
        "Location": "Quadrangle/Teatro Preciosa",
        "Club Moderator": "SSgt. David",
        "Number of Members": 40
    }
}
#sends msg
def Show_info(event=None):

    club_id = document.getElementById("club").value
    output = document.getElementById("strings")

    if club_id == "NA":
        output.textContent = "Please select a club."
        return

    club = clubs.get(club_id)
    #all the info of clubs
    info = (
        f"CLUB INFORMATION:\n\n"
        f"Name: {club['Name']}\n"
        f"Description: {club['Description']}\n"
        f"Meeting Time: {club['Meeting Time']}\n"
        f"Location: {club['Location']}\n"
        f"Club Moderator: {club['Club Moderator']}\n"
        f"Number of Members: {club['Number of Members']}"
    )

    display(info, target="strings", append=False)