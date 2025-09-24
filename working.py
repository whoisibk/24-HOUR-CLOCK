import re
import sys


def main():
    print(convert(input("Hours: ")))



def convert(s):
    ...
    pattern = (
               r"^(?P<hour1>[1-9][0-2]?):?(?P<minute_digits1>[0-5]\d)? (?P<meridian1>AM|PM)"
               r" to (?P<hour2>[1-9][0-2]?):?(?P<minute_digits2>[0-5]\d)? (?P<meridian2>AM|PM)$"
              )     # defining the pattern for the time, as well as defining the edge cases

    matches = re.search(pattern, s)
    if not matches or int(matches.group(1))>12 or int(matches.group(2))>59 or int(matches.group(4))>12 or int(matches.group(5)) > 59:
        raise ValueError("Caught ValueError ")
    
    if matches:

        hour1 = int(matches.group("hour1"))
        hour2 = int(matches.group("hour2"))

        minute_digit1 = matches.group("minute_digits1")
        minute_digit2 = matches.group("minute_digits2")

        meridian1 = matches.group("meridian1")
        meridian2 = matches.group("meridian2")

    ## FIRST CLOCK TO BE FORMATTED

        if meridian1 == "PM": # if time in PM
            hour1 += 12     # adding 12 hrs to PM

            if hour1 == 24: hour1 = "12"    # 12 PM is noon not 24:00
            if minute_digit1:    # if the user decides to add minutes to the time
                hour1 = f"{hour1}:{minute_digit1}"     # formatting the look of the time
            else: hour1 = f"{hour1}:00"     # add default minutes to 24-hr clock
        else:
            if minute_digit1: #if time in AM
                if hour1 >= 10:
                    if hour1 == 12: hour1 = "00" # reset hour to be 00 at 12 AM
                    hour1 = f"{hour1}:{minute_digit1}"
                else: hour1 = f"0{hour1}:{minute_digit1}"     # adding prefix 0 if hour < 10
            else:
                if hour1 >= 10:
                    if hour1 == 12: hour1 = "00"
                    hour1 = f"{hour1}:00"
                else: hour1 = f"0{hour1}:00"

    ## SECOND CLOCK TO BE FORMATTED

        if meridian2 == "PM": # if time in PM
            hour2 += 12     # adding 12 hrs to PM

            if hour2 == 24: hour2 = 12    # 12 PM is noon not 24:00
            if minute_digit2:    # if the user decides to add minutes to the time
                hour2 = f"{hour2}:{minute_digit2}"     # formatting the look of the time
            else: hour2 = f"{hour2}:00"     # add default minutes to 24-hr clock
        else:
            if minute_digit2: #if time in AM
                if hour2 >= 10:
                    if hour2 == 12: hour2 = 00 # reset hour to be 00 at 12 AM
                    hour2 = f"{hour2}:{minute_digit2}"
                else: hour2 = f"0{hour2}:{minute_digit2}"     # adding prefix 0 if hour < 10
            else:
                if hour2 >= 10:
                    if hour2 == 12: hour2 = "00"
                    hour2 = f"{hour2}:00"
                else: hour2 = f"0{hour2}:00"

        return f"{hour1} to {hour2}"



if __name__ == "__main__":
    main()
