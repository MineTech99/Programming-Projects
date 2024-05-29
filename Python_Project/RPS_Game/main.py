# Main System
class RPS_Game_Class:
    def __init__(self):
        # Resources
        self.player_choice = None
        self.all_choices = {"R", "P", "S"}
        self.rounds = 1
        self.draw = 0
        self.win = 0
        self.lose = 0
        self.main()

    def leaderboard(self, code):
        if code == "R":
            return self.rounds
        elif code == "D":
            self.draw += 1
        elif code == "W":
            self.win += 1
            self.rounds += 1
        elif code == "L":
            self.lose += 1
            self.rounds += 1
        elif code == "F":
            if self.win > self.lose:
                return "Win"
            elif self.win < self.lose:
                return "Lost"
            else:
                print("Error, Stage 5")
                exit()
        else:
            print("Error, Stage 4")
            exit()

    def cpu_choice_function(self):
        cpu = self.all_choices.pop()
        self.all_choices.add(cpu)
        return cpu

    def check(self):
        choices = self.player_choice + self.cpu_choice_function()
        if choices == "RR":
            return "D R"
        elif choices == "PP":
            return "D P"
        elif choices == "SS":
            return "D S"
        elif choices == "PR":
            return "W R"
        elif choices == "SP":
            return "W P"
        elif choices == "RS":
            return "W S"
        elif choices == "SR":
            return "L R"
        elif choices == "RP":
            return "L P"
        elif choices == "PS":
            return "L S"
        else:
            print("Error, Stage 1!")
            exit()

    def main(self):
        print("\nWelcome to Rock, Paper and Scissors!"
              "\nThe rules are simple:"
              "\n#   R   P   S   <---Player"
              "\nR   D   W   L"
              "\nP   L   D   W"
              "\nS   W   L   D")
        while True:
            try:
                rounds = int(input("\nHow many rounds of R.P.S, Do you want to play?"
                               "\n>>> "))
            except ValueError as error:
                print(error)
                continue
            if rounds % 2 == 0:
                rounds += 1
                print("\n\nRounds are converted into odd number for a result:"
                      f"\nThe number of Rounds now are {rounds}")
            
            while True:
                if rounds <= 0:
                    break
                else:
                    self.player_choice = input(f"\n\nRound {self.leaderboard('R')}!"
                                            f"\nGive your choice between Rock(R), Paper(P) or Scissor(S):"
                                            f"\n>>> ")

                    if self.player_choice.upper() not in self.all_choices:
                        print("\nInvalid Input, Try Again!")
                        continue

                    # Receive the result
                    results_list = self.check().split()

                    # Format the result
                    if results_list[0] == "D":
                        print(f"\nThe Round is Drawn! Round {rounds} To Be Done Again!" * 5)
                    elif results_list[0] == "W":
                        print("\nYou Win the Round!" * 5)
                        rounds = rounds - 1
                    elif results_list[0] == "L":
                        print("\nYou Lost the match!" * 5)
                        rounds = rounds - 1
                    else:
                        print("Error, Stage 2!")
                        exit()

                    self.leaderboard(results_list[0])

                    if results_list[1] == "R":
                        print("\nThe CPU's choice was Rock!")
                    elif results_list[1] == "P":
                        print("\nThe CPU's choice was Paper!")
                    elif results_list[1] == "S":
                        print("\nThe CPU's choice was Scissor!")
                    else:
                        print("Error, Stage 3!")

            print(f"\nAll rounds completed!"
                  f"\nYou {self.leaderboard('F')} the Match!"
                  f"\nYou Drew {self.draw} Round(s)"
                  f"\nYou Won {self.win} Round(s)"
                  f"\nYou Lost {self.lose} Round(s)"
                  f"\nThankyou For Playing!")
            break

if __name__ == "__main__":
    output = RPS_Game_Class()

