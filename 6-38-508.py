def get_month_name(month_num):
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    if 1 <= month_num <= 12:
        return months[month_num - 1]
    else:
        return "Invalid month"

n = int(input("กรอกเลขเดือน (1-12): "))
print(get_month_name(n))