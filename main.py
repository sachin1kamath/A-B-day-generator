# Main code for the generator. Takes school breaks and week length to generate the A-Day B-Day schedule.
import datetime

start_date = datetime.date(2025, 9, 4)
end_date = datetime.date(2026, 8, 16)
## Days that school isn't in session (in chronological order)
## breaks are tuples; start of break is [1] and end of break is [2]
break1 = (datetime.date(2025, 9, 23), datetime.date(2025, 9, 24))
day_off1 = datetime.date(2025, 10, 2)
day_off2 = datetime.date(2025, 10, 13)
day_off3 = datetime.date(2025, 11, 4)
day_off4 = datetime.date(2025, 11, 11)
break2 = (datetime.date(2025, 11, 26), datetime.date(2025, 11, 28))
break3 = (datetime.date(2025, 12, 24), datetime.date(2026, 1, 2))
break4 = (datetime.date(2026, 1, 19), datetime.date(2026, 1, 23))
break5 = (datetime.date(2026, 2, 16), datetime.date(2026, 2, 20))
break6 = (datetime.date(2026, 4, 2), datetime.date(2026, 4, 10))
day_off5 = datetime.date(2026, 5, 25)

days_not_in_school = [break1, day_off1, day_off2, day_off3, day_off4, break2, break3, break4, break5, break6, day_off5]

def schedule_generator(start_date, end_date, days_off):
    date = input("")