import datetime

current_date = datetime.date.today()
date_string = current_date.strftime("%Y-%m-%d")

print(date_string[0])
print(type(date_string))