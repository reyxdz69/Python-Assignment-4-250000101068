# Assignment 4, Question 38
# Compare local and global variables with the same name

station = "Library roof"


def show_temporary_station():
    station = "Workshop entrance"
    print("Inside function:", station)


if __name__ == "__main__":
    print("Before function call:", station)
    show_temporary_station()
    print("After function call:", station)
