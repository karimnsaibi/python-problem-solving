import re

def main():
    print(convert(input("Hours: ")))

def convert(s):
    pattern = r"^(\d{1,2}(:\d{2})?) (AM|PM) to (\d{1,2}(:\d{2})?) (AM|PM)$"
    match = re.match(pattern, s)

    if not match:
        raise ValueError("Invalid format")
    start_time, _, start_period, end_time, _, end_period = match.groups()
    start_24 = convert_to_24_hour(start_time, start_period)
    end_24 = convert_to_24_hour(end_time, end_period)
    return f"{start_24} to {end_24}"

def convert(s):
    # Split input into two times (start and end)
    if " to " not in s:
        raise ValueError("Invalid format")

    start, end = s.split(" to ")

    # Convert both times
    start_24 = convert_time(start)
    end_24 = convert_time(end)

    return f"{start_24} to {end_24}"

def convert_time(time_str):
    # Match time format with optional minutes
    match = re.match(r'(\d{1,2})(?::(\d{2}))? (AM|PM)', time_str)
    if not match:
        raise ValueError("Invalid time format")

    hours, minutes, period = match.groups()
    hours = int(hours)
    minutes = int(minutes or 0)

    # Validate hours and minutes
    if not (1 <= hours <= 12) or not (0 <= minutes < 60):
        raise ValueError("Invalid time")

    # Convert to 24-hour format
    if period == 'AM' and hours == 12:
        hours = 0
    elif period == 'PM' and hours != 12:
        hours += 12

    return f"{hours:02}:{minutes:02}"


if __name__ == "__main__":
    main()
