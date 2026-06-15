from utils.score_utils import calculate_average, classify_student
from datetime import datetime as dt
from colorama import Fore, Style, init

init(autoreset=True)


def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for idx, student in enumerate(records, 1):
        avg = calculate_average(student["scores"])
        rank = classify_student(avg)

        print(
            f"{idx}. [{student['student_id']}] {student['name']} | "
            f"Điểm: {student['scores']} | ĐTB: {avg:.2f} - {rank}"
        )
    print("-" * 33)


def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed = 0
    failed = 0

    for student in records:
        if calculate_average(student["scores"]) >= 5.0:
            passed += 1
        else:
            failed += 1

    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed}")
    print(f"Số sinh viên cần cải thiện: {failed}")

    try:
        with open("learning_report.txt", "w", encoding="utf-8") as file:
            file.write(f"BÁO CÁO HỌC TẬP - {dt.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write("=================================\n")
            file.write(f"Tổng số sinh viên: {total_students}\n")
            file.write(f"Số sinh viên đạt yêu cầu: {passed}\n")
            file.write(f"Số sinh viên cần cải thiện: {failed}\n")

        print(
            Fore.GREEN
            + ">> Đã xuất báo cáo ra file learning_report.txt"
            + Style.RESET_ALL
        )
    except Exception as e:
        print(Fore.RED + f">> Lỗi khi ghi file: {e}" + Style.RESET_ALL)
