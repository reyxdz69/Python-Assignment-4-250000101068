# Assignment 4, Question 29
# Demonstrate positional arguments

def show_slot(project, room, hour):
    print(f"{hour}:00 | {room} | {project}")


if __name__ == "__main__":
    show_slot("HeatWatch", "Lab 204", 10)
