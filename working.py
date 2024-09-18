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

def convert_to_24_hour(time, period):
    if ':' in time:
        hours, minutes = time.split(':')
    else:
        hours, minutes = time, '00'
    hours, minutes = int(hours), int(minutes)
    if period == 'AM':
        if hours == 12:
            hours = 0
    elif period == 'PM':
        if hours != 12:
            hours += 12
    if not (0 <= hours < 24 and 0 <= minutes < 60):
        raise ValueError("Invalid time")
    return f"{hours:02}:{minutes:02}"

if __name__ == "__main__":
    main()
