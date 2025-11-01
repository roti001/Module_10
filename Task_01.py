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

def main():
    h = Elevator(1, 10)

    h.go_to_floor(5)

    h.go_to_floor(1)

if __name__ == "__main__":
    main()
