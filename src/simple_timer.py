import time
import os
import sys

def clear_screen() -> None:
    platform = sys.platform

    if platform == "win32":
        os.system("cls")
    else:
        os.system("clear")

def main() -> None:
    clear_screen()

    days, hours, minutes, seconds = 0, 0, 0, 0

    while True:
        try:
            seconds += 1

            if seconds == 60: seconds = 0; minutes += 1
            if minutes == 60: minutes = 0; hours += 1
            if hours == 24: hours = 0; days += 1

            print(f"{days} дней, {hours} часов, {minutes} минут, {seconds} секунд")

            time.sleep(1)
            clear_screen()
        except KeyboardInterrupt:
            sys.exit()

if __name__ == "__main__":
    main()
