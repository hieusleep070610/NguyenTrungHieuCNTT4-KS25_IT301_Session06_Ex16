"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """Xoay bằng pop đầu và append cuối."""
    result = list(drivers)
    if not result:
        return result
    steps = k % len(result)
    count = 0

    while count < steps:
        result.append(result.pop(0))
        count += 1
    return result


def rotate_v2(drivers, k):
    """Xoay bằng hai lát cắt; O(n) thời gian và O(n) bộ nhớ phụ."""
    if not drivers:
        return []

    offset = k % len(drivers)
    return drivers[offset:] + drivers[:offset]


def next_round_message(drivers, k):
    """Tạo thông báo từ kết quả hai lát cắt; O(n) thời gian và O(n) bộ nhớ."""
    rotated = rotate_v2(drivers, k)
    if not rotated:
        return "Chưa có tài xế nào trong hàng."

    following = ", ".join(rotated[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {rotated[0]}, tiếp theo: {following}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
