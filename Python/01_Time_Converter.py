def format_seconds(seconds):
    hours = seconds // 60
    mins = seconds % 60

    result = ""

    if hours > 0:
        if hours == 1:
            result += "1hr"
        else:
            result += f"{hours} hrs"

    if mins > 0:
        if result:
            result += " "
        if mins == 1:
            result += "1 minute"
        else:
            result += f"{mins} minutes"

    return result



seconds = int(input("Enter number of seconds: "))
print(format_seconds(seconds))
