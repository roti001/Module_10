class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom
        print(f"Elevator is now at floor {self.current_floor}")

    def floor_up(self):
        if self.current_floor < self.top:
            self.current_floor += 1
            print(f"Elevator moved up to floor {self.current_floor}")
        else:
            print("Already at the top floor!")

    def floor_down(self):
        if self.current_floor > self.bottom:
            self.current_floor -= 1
            print(f"Elevator moved down to floor {self.current_floor}")
        else:
            print("Already at the bottom floor!")

    def go_to_floor(self, target):
        print(f"Moving elevator to floor {target}...")
        while self.current_floor < target:
            self.floor_up()
        while self.current_floor > target:
            self.floor_down()
        print(f"Elevator arrived at floor {self.current_floor}")


class Building:
    def __init__(self, bottom, top, num_elevators):
        self.elevators = []
        for i in range(num_elevators):
            elevator = Elevator(bottom, top)
            self.elevators.append(elevator)
        print(f"Building created with {num_elevators} elevators.")

    def run_elevator(self, elevator_number, destination_floor):
        if 1 <= elevator_number <= len(self.elevators):
            print(f"\nRunning Elevator {elevator_number} to floor {destination_floor}:")
            self.elevators[elevator_number - 1].go_to_floor(destination_floor)
        else:
            print("Invalid elevator number!")

    def fire_alarm(self):
        print("\n🚨 Fire alarm activated! All elevators returning to the bottom floor!")
        for i, elevator in enumerate(self.elevators, start=1):
            print(f"\nElevator {i}:")
            elevator.go_to_floor(elevator.bottom)
        print("\nAll elevators are now at the bottom floor. Building is safe.")


def main():
    building = Building(1, 10, 2)

    building.run_elevator(1, 6)
    building.run_elevator(2, 8)

    building.fire_alarm()


if __name__ == "__main__":
    main()
