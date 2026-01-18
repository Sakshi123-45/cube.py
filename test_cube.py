def square_cube(num):
    return num**2, num**3

def test_square_cube():
    assert square_cube(4) == (16,64)