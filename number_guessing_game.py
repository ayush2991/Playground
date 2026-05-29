import math


class NumberGuessingGame:
    _LOW = 1000
    _HIGH = 1000000

    def __init__(self) -> None:
        self._current_high = self._HIGH
        self._current_low = self._LOW
        self._current_guess = None
        self._guess_count = 0

    def greet(self) -> None:
        print("Welcome to the Number Guessing Game!")
        print(
            f"You can pick a number between {self._LOW} and {self._HIGH} and I will guess it in {int(math.log(self._HIGH - self._LOW, 2) + 1)} turns or less.")
        print("Are you ready? Let's play!")

    def _step(self) -> bool:
        self._guess_count += 1
        self._current_guess = (self._current_high + self._current_low) // 2
        print(f"My guess is {self._current_guess}")
        feedback = input(
            "Is your number \n  1. The same? \n  2. Higher \n  3. Lower\n")
        if feedback == "1":
            return True
        elif feedback == "2":
            self._current_low = self._current_guess + 1
        elif feedback == "3":
            self._current_high = self._current_guess - 1
        else:
            print(f"Invalid feedback {feedback}")
        return False
        
    def play(self) -> None:
        while not self._step():
            continue
        print(self._success_message())

    def _success_message(self):
        return f"Yay! Looks like I guessed it in {self._guess_count} turn(s)!"


if __name__ == "__main__":
    number_guessing_game = NumberGuessingGame()
    number_guessing_game.greet()
    number_guessing_game.play()