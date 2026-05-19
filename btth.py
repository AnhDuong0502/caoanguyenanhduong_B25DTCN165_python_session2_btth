from datetime import datetime # import để lấy thư viện
import sys
patient_name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_fee = float(input("Nhập chi phí khám: "))
 

if patient_name =='':
    print('Tên không được để trống')
    sys.exit()
elif birth_year < 1900 or birth_year >= datetime.now().year:
    print('Năm sinh phải nằm trong khoảng hợp lệ (1900 → năm hiện tại)')
    sys.exit()
elif days_sick < 0:
    print('Số ngày bị bệnh ≥ 0')
    sys.exit()
elif body_temperature <30 or  body_temperature> 45:
    print('Nhiệt độ nằm trong khoảng 30 → 45°C')
    sys.exit()
elif medical_fee < 0:
    print('Chi phí khám > 0')
    sys.exit()

age_patient = datetime.now().year-birth_year;
fee=0.1*medical_fee
total_fee=medical_fee+fee
 

if body_temperature > 38 and days_sick >3:
    result = 'Nguy hiểm'
elif body_temperature > 38 :
    result = 'Sốt cao'
elif body_temperature > 37.5:
    result ='Sốt nhẹ'
else :
    result='Bình thường'


if  result == 'Nguy hiểm':
    if age_patient>60:
        result1='Cấp cứu'
    else:
        result1='Ưu tiên cao'
else:
        result1='Bình thường'

result2 ='Cao' if total_fee>500000 else "Thấp"
print('\n ---kết quả---')
print(f'Tên:{patient_name}')
print(f'Tuổi:{age_patient}')
print(f'nhiệt độ:{body_temperature}')
print(F'Số ngày bệnh:{days_sick}')
print(f'\n Tình trạng:{result}')
print(f'Mức độ ưu tiên:{result1}')
print(f'\n Tổng chi phí:{total_fee}')
print(f'Mức chi phí : {result2}')