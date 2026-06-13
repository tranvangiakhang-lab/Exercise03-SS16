patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def display_patients(patient_list):
    """
    Hiển thị danh sách bệnh nhân
    """

    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for index, patient in enumerate(patient_list):
        print(
            f"{index + 1}. Mã: {patient[0]} | "
            f"Tên: {patient[1]} | "
            f"Giới tính: {patient[2]} | "
            f"Bệnh: {patient[3]}"
        )


def validate_gender(gender_input):
    """
    Kiểm tra giới tính hợp lệ
    """

    gender = gender_input.strip().lower()

    return gender == "nam" or gender == "nu"



def find_patient_index(patient_list, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã
    """

    patient_id = patient_id.strip().upper()

    for index, patient in enumerate(patient_list):

        if patient[0] == patient_id:
            return index

    return -1



def add_patient(patient_list):
    """
    Thêm bệnh nhân mới
    """

    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")


    patient_id = input("Nhập mã bệnh nhân: ")

    patient_id = patient_id.strip().upper()


    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return


    if find_patient_index(patient_list, patient_id) != -1:
        print(
            "Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!"
        )
        return



    name = input("Nhập tên bệnh nhân: ")

    name = name.strip().title()


    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return



    while True:

        gender_input = input("Nhập giới tính Nam/Nu: ")

        if validate_gender(gender_input):

            gender = gender_input.strip().lower()

            if gender == "nam":
                gender = "Nam"
            else:
                gender = "Nu"

            break

        else:
            print(
                "Giới tính không hợp lệ, vui lòng nhập lại!"
            )



    diagnosis = input("Nhập chẩn đoán bệnh: ")

    diagnosis = diagnosis.strip().capitalize()


    if diagnosis == "":
        print("Chẩn đoán bệnh không được để trống!")
        return



    new_patient = [
        patient_id,
        name,
        gender,
        diagnosis
    ]


    patient_list.append(new_patient)


    print("Tiếp nhận bệnh nhân thành công!")



def update_diagnosis(patient_list):
    """
    Cập nhật chẩn đoán bệnh
    """

    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")


    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    )


    patient_id = patient_id.strip().upper()


    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return



    index = find_patient_index(
        patient_list,
        patient_id
    )


    if index == -1:

        print(
            f"Không tìm thấy hồ sơ mang mã {patient_id}!"
        )

        return



    patient = patient_list[index]


    print(
        "Tìm thấy bệnh nhân:",
        patient[1]
    )

    print(
        "Chẩn đoán hiện tại:",
        patient[3]
    )


    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    )


    new_diagnosis = new_diagnosis.strip().capitalize()


    if new_diagnosis == "":

        print(
            "Chẩn đoán bệnh không được để trống!"
        )

        return



    patient[3] = new_diagnosis


    print(
        "Cập nhật chẩn đoán bệnh thành công!"
    )



def search_by_disease(patient_list):
    """
    Tìm kiếm bệnh nhân theo tên bệnh
    """

    print(
        "----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----"
    )


    keyword = input(
        "Nhập từ khóa tên bệnh: "
    )


    keyword_check = keyword.strip()


    if keyword_check == "":
        print(
            "Từ khóa tìm kiếm không được để trống!"
        )
        return



    keyword = keyword.lower()


    count = 0


    print("Kết quả tìm kiếm:")


    for patient in patient_list:


        if keyword in patient[3].lower():

            count += 1


            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )


    if count == 0:

        print(
            "Không tìm thấy bệnh nhân nào phù hợp."
        )


    print(
        f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword_check}'."
    )



def show_menu():
    """
    Hiển thị menu
    """

    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====

1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình

===========================================
""")




while True:

    show_menu()


    try:

        choice = int(
            input("Nhập lựa chọn của bạn: ")
        )


    except:

        print(
            "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
        )

        continue



    if choice == 1:

        display_patients(patients)


    elif choice == 2:

        add_patient(patients)


    elif choice == 3:

        update_diagnosis(patients)


    elif choice == 4:

        search_by_disease(patients)


    elif choice == 5:

        print(
            "Cảm ơn bác sĩ đã sử dụng hệ thống!"
        )

        break


    else:

        print(
            "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
        )