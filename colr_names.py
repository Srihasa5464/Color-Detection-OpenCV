def get_color_name(h, s, v):

    # Black
    if v < 45:
        return "Black"

    # White
    if s < 30 and v > 200:
        return "White"

    # Gray
    if s < 30:
        return "Gray"

    # Brown
    if 5 <= h <= 25 and v < 150:
        return "Brown"

    # Red
    if h <= 8 or h >= 172:
        if s < 150 and v > 150:
            return "Pink"
        return "Red"

    # Orange
    elif 9 <= h <= 18:
        return "Orange"

    # Yellow
    elif 19 <= h <= 34:
        return "Yellow"

    # Green
    elif 35 <= h <= 85:
        return "Green"

    # Cyan
    elif 86 <= h <= 99:
        return "Cyan"

    # Blue
    elif 100 <= h <= 124:
        return "Blue"

    # Purple
    elif 125 <= h <= 145:
        return "Purple"

    # Pink
    elif 146 <= h <= 171:
        return "Pink"

    return "Red"