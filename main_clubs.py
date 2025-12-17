from pyscript import display, document

# Dictionary of all clubs
clubs = {
    "Marching Band": {
        "description": "Perform and practice marching routines for events.",
        "meeting_time": "Tuesday and Wednesday 03:00-4:30 PM",
        "location": "Band Room",
        "moderator": "Mr. Emilio Alumno",
        "members": 20
    },
    "Glee Club": {
        "description": "Vocal performances and music-related activities.",
        "meeting_time": "Monday 03:00-05:00 PM",
        "location": "High School Music Room",
        "moderator": "Mr. Denver Martin",
        "members": 15
    },
    "Dance Club": {
        "description": "Dance practice and performances for school events.",
        "meeting_time": "Tuesday 03:00-05:00 PM",
        "location": "Teatro Preciosa",
        "moderator": "Mr. Alfred Cases",
        "members": 18
    },
    "Math Club": {
        "description": "Explores mathematical concepts and problem-solving.",
        "meeting_time": "Monday 02:30-03:00 PM",
        "location": "Room 404",
        "moderator": "Mr. Nicole Gabuya",
        "members": 12
    },
    "Science Club": {
        "description": "Encourages scientific thinking through experiments and research.",
        "meeting_time": "Tuesday 03:00-04:00 PM",
        "location": "Room 404",
        "moderator": "Ms. Jameelyn Maramag",
        "members": 22
    },
    "Communications Arts Club": {
        "description": "Focuses on media, communication, and arts activities.",
        "meeting_time": "Wednesday 03:00-04:00 PM, Friday 03:00-04:00 PM",
        "location": "Room 406",
        "moderator": "Ms. Yannis Fernandez",
        "members": 14
    },
    "COCC": {
        "description": "Cadet Officer Candidate Course training program.",
        "meeting_time": "Wednesday 02:30-04:30 PM",
        "location": "Quadrangle/ Teatro Preciosa",
        "moderator": "SSgt. Jemima David PA (Res)",
        "members": 16
    },
    "Social Science Club": {
        "description": "Discusses social issues and community projects.",
        "meeting_time": "Tuesday 03:00-04:00 PM",
        "location": "Room 409",
        "moderator": "Mr. Roberto Lim",
        "members": 13
    },
    "Volleyball Varsity": {
        "description": "Varsity-level volleyball practice and competitions.",
        "meeting_time": "Wednesday 03:00-04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 20
    },
    "Basketball Varsity": {
        "description": "Varsity-level basketball practice and competitions.",
        "meeting_time": "Monday 03:00-04:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Adrian Ruiz",
        "members": 18
    }
}

# Function to display selected club info
def display_club_info(e=None):
    club_name = document.getElementById("clubSelect").value
    club = clubs.get(club_name)

    if club:
        html = f"""
        <h5>{club_name}</h5>
        <p><strong>Description:</strong> {club['description']}</p>
        <p><strong>Meeting Time:</strong> {club['meeting_time']}</p>
        <p><strong>Location:</strong> {club['location']}</p>
        <p><strong>Club Moderator:</strong> {club['moderator']}</p>
        <p><strong>Number of Members:</strong> {club['members']}</p>
        """
        display(html, target="clubInfo")
    else:
        display("Please select a valid club.", target="clubInfo")
