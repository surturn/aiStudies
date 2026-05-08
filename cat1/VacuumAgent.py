import random


# 1. THE ENVIRONMENT

ROOMS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']


class Environment:
    def __init__(self):
        # Randomly make each room 'Dirty' or 'Clean'
        self.grid = {room: random.choice(['Dirty', 'Clean']) for room in ROOMS}

    def is_dirty(self, room):
        return self.grid[room] == 'Dirty'

    def clean(self, room):
        self.grid[room] = 'Clean'



# 2. Vacuum goal-based agent

class SmartVacuumAgent:
    def __init__(self):
        # Model memory
        self.dirty_rooms_list = []

    def run(self, env):
        print("Scanning the house to build a cleaning plan")

        # 1. Scan and remember rooms
        for room in ROOMS:
            if env.is_dirty(room):
                self.dirty_rooms_list.append(room)

        # If the list is empty all rooms are clean
        if len(self.dirty_rooms_list) == 0:
            print("The house is already clean!.")
            return

        print(f"Found dirt in rooms: {self.dirty_rooms_list}\n")

        # 2. ACT: Only travel to the rooms the dirty list
        for target_room in self.dirty_rooms_list:
            print(f"Moving directly to Room {target_room} -> Action: SUCK")
            env.clean(target_room)

        print("\nFinished! Shutting down.")



# 3. RUN THE CODE

if __name__ == "__main__":

    world = Environment()
    smart_robot = SmartVacuumAgent()

    print("Initial Room States:", world.grid, "\n")

    # Turn the robot on
    smart_robot.run(world)

    print("\nFinal Room States:", world.grid)