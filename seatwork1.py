from pyscript import document, display

my_list = ["Ducut", "Mallari", "Manuntag"]


def show_list():
    output = document.getElementById("output")
    output.innerHTML = ""

    for item in my_list:
        display(item, target="output")


def append_value(e):
    value = document.getElementById("user_input").value.strip()
    message = document.getElementById("message")

    if value:
        my_list.append(value)
        message.innerHTML = f"Congratulations {value}! You are now part of the Comm Arts Club."
        show_list()
    else:
        message.innerHTML = "Please enter a valid name."

    document.getElementById("user_input").value = ""


def delete_value(e):
    value = document.getElementById("user_input").value.strip()
    message = document.getElementById("message")

    if value in my_list:
        my_list.remove(value)
        message.innerHTML = f"Data Deleted! {value} removed from Comm Arts Club."
        show_list()
    else:
        message.innerHTML = f"Sorry {value}, your name is not on the list."

    document.getElementById("user_input").value = ""


show_list()