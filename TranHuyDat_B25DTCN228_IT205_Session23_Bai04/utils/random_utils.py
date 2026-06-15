import random
import string


def generate_assignment_code():
    print("\n=== MÃ BÀI TẬP ===")

    characters = string.ascii_uppercase + string.digits

    random_part = "".join(random.choices(characters, k=4))
    print(f"Mã bài tập của bạn là: PY-{random_part}")
