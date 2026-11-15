class Student:

    def __init__(self, name):
        self.name = name
        self.stats = {"energy": 70, "happiness": 90, "social life": 50, "academics": 80, "health": 80}

    def show_stats(self):
        for stat, value in self.stats.items():
            print(stat, ":",value)

    def change_stats(self,stat,amount):
        new_value = self.stats[stat] + amount
        self.stats[stat] = min(100, max(0, new_value))

s = Student("A")
s.change_stats("energy", -20)
s.change_stats("health", 500)
s.show_stats()