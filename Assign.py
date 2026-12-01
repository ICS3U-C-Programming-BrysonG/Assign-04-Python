#!/usr/bin/env python3
# Created By: Bryson Grant
# Date: 11 29 2026
# This program get two different numbers and tells
# the user the lowest common multiple

def main():
    counter_1 = 1
    counter_2 = 1
# Get numbers from the user
    print("Welcome to Bryson's lowest common multiple calculator! \n")
    number_1 = input("Enter the first positive number: ")
    number_2 = input("Enter your second positive integer: ")
# Check if the inputs are numbers
    try:
        number_1_int = int(number_1)
        number_2_int = int(number_2)
    except:
        print("One of your numbers is not a valid number")

#Check if they are positive numbers
    if number_1_int < 0 or number_2_int < 0:
        print("One of your numbers is not a positive number")
    else:
        lowest_common_multiple_1 = number_1_int
        lowest_common_multiple_2 = number_2_int
        while True:
            if lowest_common_multiple_1 == lowest_common_multiple_2:
                print("The LCM of {} and {} is {}".format(number_1_int, number_2_int, lowest_common_multiple_1))
                break
            else:
                lowest_common_multiple_1 = number_1_int * counter_1
                print("{} * {} = {}".format(number_1_int, counter_1, lowest_common_multiple_1))
                counter_1 = counter_1 + 1
                if lowest_common_multiple_1 == lowest_common_multiple_2:
                    break
                else:
                    if lowest_common_multiple_1 > lowest_common_multiple_2:
                        while True:
                            lowest_common_multiple_2 = number_1_int * counter_2
                            print("{} * {} = {}".format(number_1_int, counter_2, lowest_common_multiple_2))
                            counter_2 = counter_2 + 1
                            if lowest_common_multiple_1 == lowest_common_multiple_2:
                                print("The LCM of {} and {} is {}".format(number_1_int, number_2_int, lowest_common_multiple_1))
                                break
                            else:
                                if lowest_common_multiple_1 < lowest_common_multiple_2:
                                    break



if __name__ == "__main__":
    main()
