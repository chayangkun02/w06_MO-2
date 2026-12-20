from WorkdayStudent import WorkdayStudent
from WeekendStudent import WeekendStudent

w_std1 = WorkdayStudent("6814931002", "บัค บันนี่", 3.25, 18, 180, engScore=True, itScore=True)
print(w_std1)
print(f"ค่าเทอม: {w_std1.enrollFee():,} บาท")
print(f"สถานะจบการศึกษา: {w_std1.isGraduate()}")
print("-" * 40)

we_std1 = WeekendStudent("6814930000", "วินนี่ หยาง", 2.50, 15)
print(we_std1)
print(f"ค่าเทอม: {we_std1.enrollFee():,} บาท")
print(f"สถานะจบการศึกษา: {we_std1.isGraduate()}")