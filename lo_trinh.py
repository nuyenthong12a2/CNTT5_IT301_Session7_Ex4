"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    if pos < 1 or pos > len(route) + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {len(route) + 1}")
    name = check_name(name)
    route.append(name)  # thêm một ô ở cuối (tạm giữ tên mới)
    shifted = 0         # đếm số điểm đã dịch sang phải
    index = len(route) - 1
    # dịch từ CUỐI về vị trí chèn: đi ngược lại sẽ ghi đè mất điểm dừng
    while index > pos - 1:
        route[index] = route[index - 1]
        index -= 1
        shifted += 1
    route[pos - 1] = name
    return shifted


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    if pos < 1 or pos > len(route):
        raise ValueError(f"Vị trí phải từ 1 đến {len(route)}")
    removed_name = route[pos - 1]
    shifted = 0  # đếm số điểm đã dịch sang trái
    # dịch từ TRƯỚC ra sau: điểm sau lấp vào chỗ điểm trước
    for index in range(pos - 1, len(route) - 1):
        route[index] = route[index + 1]
        shifted += 1
    route.pop()  # bỏ ô cuối (đã thừa)
    return removed_name, shifted


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    left, right = i, j
    swaps = 0  # số lần đổi chỗ
    while left < right:
        route[left], route[right] = route[right], route[left]
        left += 1
        right -= 1
        swaps += 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    size = len(route)
    if k < 1 or k > size:
        raise ValueError(f"Vị trí phải từ 1 đến {size}")
    if k == 1:
        return 0  # bắt đầu từ điểm 1: giữ nguyên
    swaps = reverse_range(route, 0, k - 2)         # đảo đoạn đầu (các điểm đi trước điểm k)
    swaps += reverse_range(route, k - 1, size - 1)  # đảo đoạn sau (từ điểm k trở đi)
    swaps += reverse_range(route, 0, size - 1)      # đảo cả lộ trình
    return swaps