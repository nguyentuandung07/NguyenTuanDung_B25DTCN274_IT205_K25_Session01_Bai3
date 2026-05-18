patient_name = input("Nhập họ và tên bệnh nhân: ")
medical_record_code = input("Nhập mã bệnh án (BNxxxx hoặc BAxxxx): ")
clinic_department = input("Nhập khoa/phòng khám chỉ định: ")

medical_record = f"""
-------------------------------
PHIẾU KHÁM BỆNH ĐIỆN TỬ
-------------------------------
Họ và tên bệnh nhân: {patient_name}
Mã bệnh án: {medical_record_code}
Khoa/Phòng khám chỉ định: {clinic_department}
-------------------------------
Xác nhận tiếp nhận thông tin thành công!
"""

print(medical_record)
