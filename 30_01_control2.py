class Team:
    def __init__(self,team_name):
        self.team_members = []
        self.team_name = team_name
        
    def add_member(self,name,position):
        member = {
            "name": name ,
            "position": position
        }
        self.team_members.append(member)
          
    
    def show_team(self):
        print(f" Состав команды: {self.team_name}")
        if not self.team_members:
            print("В команде пока нет ни одного участника.")
        else:
            for member in self.team_members:
                print(f"Имя: {member['name']} | Должность: {member['position']}")

team = Team("пупсики")
team.add_member("arut","junior developer")
team.add_member("sapphire","senior developer")
team.show_team()