"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

EXPECTED_BAKE_TIME = 40
preparation_time = 2

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    
    return EXPECTED_BAKE_TIME - elapsed_bake_time

def preparation_time_in_minutes(number_of_layers):
    """Calculate the total preparation time based on number of layers and time to cook one layer.

    Parameters:
        number_of_layers (int): The amount of layers to be prepared.

    Returns:
        int: The total preparation time (in minutes) derived from 'preparation_time'.

    Function that takes the number of layers for the lasagna as
    an argument and returns how many minutes the preparation will take
    based on the `preparation_time`.
    """
    
    return number_of_layers * preparation_time

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the time which has passed based on the number of layers, their preparation time, and how many minutes the
    lasagna has spent in the oven already.

    Parameters:
        number_of_layers (int): The amount of layers to be prepared.
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The total elapsed time (in minutes) derived from 'preparation_time'.

    Function that takes the number of layers for the lasagna as well as the elapsed
    bake time as arguments and returns how many minutes have been spent on baking and preparation
    based on the `preparation_time`.
    """
    
    return (number_of_layers * preparation_time) + elapsed_bake_time
