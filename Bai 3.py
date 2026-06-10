patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

#KT TRÙNG MÃ 
def find_patient_index(id_patient):
    for idx in range(len(patients)):
        if patients[idx][0] == id_patient:
            return idx
    return -1

#KT GIỚI TÍNH
def validate_gender(gender):
    if gender == "Nam" or gender == "Nu":
        return True
    return False

# KT RỖNG
def validate_emty(input):
    if input.strip() == "":
        return False
    return True

#CHỨC NĂNG: HIỂN THỊ
def display_patients():
    if patients == []:
        print("Hiện không có bệnh nhân nào đang điều trị. ")
    else:
        print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        for index in range(len(patients)):
            print(f"{index + 1}. Mã: {patients[index][0]} | Tên: {patients[index][1]} | Giới tính: {patients[index][2]} | Bệnh: {patients[index][3]}")

# Chức năng 2
def add_patient():
    id_patient = input("Nhập mã bệnh nhân: ").strip().upper()
    if (find_patient_index(id_patient) != -1):
        print("Mã bệnh nhân đã tồn tại!")
    elif not validate_emty(id_patient):
        print("Mã bệnh nhân không được để trống!")
    else:
        while True:
            name_patient = input("Nhập tên bệnh nhân: ").strip().title()
            if validate_emty(name_patient):
                break
            print("Tên bệnh nhân không được để trống!")
        while True:  
            gender_patient = input("Nhập giới tính của bệnh nhân: ").strip().title()
            if validate_gender(gender_patient):
                break
            print("Giới tính không hợp lệ, vui lòng nhập lại!")
            
        diagnosis = input("Chuẩn đoán bệnh: ").strip().title()
        patients.append([id_patient, name_patient, gender_patient, diagnosis])
        print("Tiếp nhận bệnh nhân thành công!")

# CHỨC NĂNG 3
def update_diagnosis():
    id_patient = input("Nhập mã bệnh nhân: ").strip().upper()
    if (find_patient_index(id_patient) == -1):
        print(f"Không tìm thấy hồ sơ mang mã [{id_patient}]!")
    else:
        index = find_patient_index(id_patient)
        print(f"Tìm thấy bệnh nhân: {patients[index][1]}")
        print(f"Chẩn đoán hiện tại: {patients[index][3]}")
        new_diagnosis = input("Nhập chẩn đoán mới: ")
        patients[index][3] = new_diagnosis
        print("Cập nhật chẩn đoán bệnh thành công!")
        
#CHỨC NĂNG 4
def search_by_disease():
    name_sick = input("Nhập tên bệnh: ").title()
    print("Kết quả tìm kiếm:")
    count = 0
    for index, sick in enumerate(patients):
        if name_sick in sick[3]:
            print(f"{index + 1}. Mã: {sick[0]} | Tên: {sick[1]} | Giới tính: {sick[2]} | Bệnh: {sick[3]}")
            count += 1
    print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{name_sick}'.")
def main():
    while True:
        print(f"===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====\n"
              f"1. Hiển thị danh sách bệnh nhân\n"
              f"2. Tiếp nhận bệnh nhân mới\n"
              f"3. Cập nhật chẩn đoán bệnh theo mã BN\n"
              f"4. Tìm kiếm và thống kê theo tên bệnh\n"
              f"5. Thoát chương trình\n"
              f"===========================================")
        while True:
            try:
                choice = int(input("Nhập lựa chọn của bạn: "))
                
                if 1 <= choice <= 5:
                    break
                
                print("Vui lòng nhập lựa chọn 1 - 5")
            except ValueError:
                print("Vui lòng nhập lựa chọn 1 - 5")
        
        match choice:
            case 1:
                display_patients()
            case 2:
                add_patient()
            case 3:
                update_diagnosis()
            case 4:
                search_by_disease()
            case 5:
                print("Thoát chương trình!")
                break
            
if __name__ == "__main__":
    main()