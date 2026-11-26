# Assignment 4, Question 14
# Return the square and cube using a function

def square_and_cube(number):
    return number ** 2, number ** 3


if __name__ == "__main__":
    side = 6
    face_area, cube_volume = square_and_cube(side)
    print(f"Side: {side} cm | Face area: {face_area} cm^2 | Volume: {cube_volume} cm^3")
