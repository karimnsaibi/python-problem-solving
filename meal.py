def main():
    ...


def convert(time):
    hours, minutes=time.split(':')
    return float(hours) + float(minutes)/60


if __name__ == "__main__":
    main()
