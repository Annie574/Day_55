from random import randint

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return ("<h1>Guess a number between 0 and 9</h1>"
            "<img src=https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif></br>"
            "<img src=https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExdW92anZ3NGJoanVnenZvd3VkdjE5ZDh0MDdmeHB3YncxdnF3dGY3ZCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/ASd0Ukj0y3qMM/giphy.gif>")

number_to_guess = randint(0,9)

@app.route("/<int: guessed_number>")
def guess_number(guessed_number):
    if guessed_number > number_to_guess:
        return ('<h1 style="color:violet;">Too high, try again!</h1>'
                '<img src=https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif>')
    elif guessed_number < number_to_guess:
        return ('<h1 style="color:red;">Too low, try again!</h1>'
                '<img src=https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExZHIxMTJrajg4ZmQ3ajB5cGVuNWNzb3lqaXNjM2Z0N3VnNTk5NnJldSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/48n2jkdUxbOlG/giphy.gif>')
    else:
        return ('<h1 style="color:green;">You found me!</h1>'
                '<img src=https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif>')


if __name__ == "__main__":
    app.run(debug=True)