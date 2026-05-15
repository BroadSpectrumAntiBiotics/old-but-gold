def s_convert(seconds):
    days = seconds // (24 * 3600)
    seconds %= 24 * 3600
    hours = seconds // 3600
    seconds %= 3600
    minutes = seconds // 60
    seconds %= 60
    print("\nDays:" + str(days) + "\nHours:" + str(hours) + "\nMinutes:" + str(minutes) + "\nSeconds:" + str(seconds))


s_convert(int(input("Enter seconds: ")))
