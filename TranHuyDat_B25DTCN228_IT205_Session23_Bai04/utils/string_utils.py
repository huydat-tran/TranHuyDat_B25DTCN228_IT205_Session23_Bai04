def normalize_student_names(records: list):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên")
        return

    print("\n=== CHUẨN HÓA TÊN SINH VIÊN ===")
    for record in records:
        clean_name = " ".join(record["name"].split()).title()

        record["name"] = clean_name
        print(f"{record['student_id']}: {clean_name}")

    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")
