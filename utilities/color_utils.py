import numpy

def color_to_hex(red: int, green: int, blue: int) -> str:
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

def hex_to_color(color: str) -> list[int, int, int]:
    """Turns a hex into a color"""
    stripped = color[1:]
    components = [stripped[i:i+2] for i in range(0, len(stripped), 2)]
    
    return [int(components[0], 16), int(components[1], 16), int(components[2],16)]


def get_closest_color(colors: list, color: list[int, int, int]):
    """Built From - https://stackoverflow.com/a/54244301\n
    Gets the closest color from a list of colors

    Args:
        colors (list[{name, color}]): an array of kvp name, color
        color (list[int, int, int]): an RGB triplet

    Returns:
        _type_: _description_
    """
    
    _colors = numpy.array([hex_to_color(x["color"]) for x in colors])
    color = numpy.array(color)
    
    distances = numpy.sqrt(numpy.sum((_colors-color)**2,axis=1))
    index_of_smallest = numpy.where(distances==numpy.amin(distances))
    
    return colors[index_of_smallest[0][0]]
