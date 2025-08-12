import random  # importing module
import time

def get_random_date(start_date, end_date):  # defining function
    print("Printing random date between", start_date, "and", end_date)

    date_format = "%m/%d/%Y"  # Month/Day/Year
    start_time = time.mktime(time.strptime(start_date, date_format))
    end_time = time.mktime(time.strptime(end_date, date_format))

    # Generate random timestamp between start and end
    random_time = random.uniform(start_time, end_time)

    # Convert timestamp to date string
    random_date = time.strftime(date_format, time.localtime(random_time))
    return random_date

# Display result
print("Random date =", get_random_date("01/01/2016", "12/31/2018"))
