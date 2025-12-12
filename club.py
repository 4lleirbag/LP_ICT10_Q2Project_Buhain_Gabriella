from pj import document

clubs = {
   "Robotics": {
       "name": "Robotics Club",
       "description": "Make a robot, earn the award.",
       "time": "Every Thurday 2:30 - 6:00 PM",
       "location": "Room 103",
       "advisor": "Mr. Anthony Tenna",
       "members": 12,
       "category": "Academics"
   },
   "Arts": {
       "name": "Arts Club",
       "description": "Make art, extra credit for art school applications. Competition awards.",
       "time": "Every Friday 3:15 - 5:30 PM",
       "location": "Room 404",
       "advisor": "Mr. Yatora Yaguchi",
       "members": 20,
       "category": "Creatives"
   },
   "Sports": {
       "name": "Swimming Club",
       "description": "Fitness, health, competition, and training.",
       "time": "Every Tuesday 3:00–5:30 PM",
       "location": "Gym",
       "advisor": "Coach Kenma Kozume",
       "members": 40,
       "category": "Athletics"
   },
   "Music": {
       "name": "Music Club",
       "description": "Singing, Band, Competition, etc.",
       "time": "Every Monday 4:00 – 5:30 PM",
       "location": "Room 309",
       "advisor": "Mr. Anthony Tenna (yes, again, he's cool like that)",
       "members": 45,
       "category": "Creatives"
   }
}

def show_info(event):
   selected = document.getElementById("club_select").value
   club = clubs[selected]
   info = (
       f"{club['name']}\n"
       f"Description: {club['description']}\n"
       f"Meeting Time: {club['time']}\n"
       f"Location: {club['location']}\n"
       f"Advisor: {club['advisor']}\n"
       f"Number of Members: {club['members']}\n"
       f"Category: {club['category']}"
   )
   box = document.getElementById("club_output")
   box.style.display = "block"
   box.innerText = info