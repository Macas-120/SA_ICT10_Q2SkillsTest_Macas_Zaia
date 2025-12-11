from js import document

def show_club_info(*args, **kwargs):
    club = document.getElementById("club-select").value.strip().title()  # Normalize input
    info_box = document.getElementById("club-info")

    # --- ADDED: lowercase helper for safer matching ---
    club_key = club.lower()

    clubs = {
        "Basketball": "Basketball Club\nPractice: Monday & Wednesday\nCoach: Coach Carr\nLocation: Gym",
        "Band Geeks": "Band Geeks\nMeets daily after school\nDirector: Ms. Hart\nLocation: Music Room",
        "Mathletes": "Mathletes\nCoach: Ms. Norbury\nLocation: Calculus Classroom",
        "Volleyball": "Volleyball Team\nPractice Tue/Thu\nCoach: Ms. Lopez\nLocation: Gym",
        "Cheerleaders": "Cheer Squad\nPractice Mon/Wed/Fri\nCoach: Ms. Green\nLocation: Gym",
        "Wrestling": "Wrestling Team\nPractices every weekday\nCoach: Coach Carr\nLocation: Gym",
    }

    # --- ADDED: Create lowercase version of dictionary for safer matching ---
    clubs_lower = {k.lower(): v for k, v in clubs.items()}

    # --- UPDATED: Use HTML line breaks automatically ---
    if club_key in clubs_lower:
        info_text = clubs_lower[club_key].replace("\n", "<br>")  # convert \n → <br>
        info_box.innerHTML = info_text
    else:
        info_box.innerText = "Choose a club from the list."
