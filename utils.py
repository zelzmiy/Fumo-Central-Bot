def color_hex(red: int, green: int, blue: int) -> str:
    """Creates a string representation of a color from the RGB value

    Args:
        red (int): Red Value
        green (int): Green Value
        blue (int): Blue Value

    Returns:
        str: The color hex
    """
    r = hex(red)[2:].rjust(2, "0")
    g = hex(green)[2:].rjust(2, "0")
    b = hex(blue)[2:].rjust(2, "0")
    
    return "#" + r + g + b