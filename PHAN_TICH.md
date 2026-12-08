# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 Xem lộ trình | không có | `1. <tên> -> 2. <tên> -> ...` | Lộ trình rỗng: `Lộ trình trống.` (không báo lỗi) |
| 2 Chèn điểm dừng | vị trí (chuỗi, đổi sang số nguyên), tên (chuỗi) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` Tên được bỏ khoảng trắng hai đầu. Chèn cuối: dịch 0 điểm; chèn đầu: dịch n điểm | Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Vị trí ngoài 1..n+1: `Lỗi: Vị trí phải từ 1 đến <n+1>`. Tên trống hoặc quá 40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự`. Lộ trình không đổi |
| 3 Xóa điểm dừng | vị trí (chuỗi, đổi sang số nguyên) | `Đã xóa <tên> (dịch <k> điểm).` Xóa điểm cuối: dịch 0 điểm | Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Ngoài 1..n: `Lỗi: Vị trí phải từ 1 đến <n>`. Lộ trình rỗng: `Lỗi: Vị trí phải từ 1 đến 0` |
| 4.1 Đảo ngược | không có | `Đã đảo ngược (<s> lần đổi chỗ).` s = n // 2 | Rỗng hoặc một điểm: 0 lần đổi chỗ, không lỗi |
| 4.2 Bắt đầu từ điểm thứ k | k (chuỗi, đổi sang số nguyên) | `Đã xoay (<s> lần đổi chỗ).` k = 1: giữ nguyên; k = n: điểm cuối lên đầu | Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Ngoài 1..n: `Lỗi: Vị trí phải từ 1 đến <n>`. 200.000 điểm: dưới 2 giây |
| 4 (menu phụ sai) | thao tác (chuỗi) | không có | `Lựa chọn không hợp lệ.` rồi về menu chính |
| 5 Thoát | không có | `Chúc tài xế giao hàng thuận lợi!` | không có |
| Menu chính sai | lựa chọn (chuỗi) | không có | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi in lại menu |

Hàm nghiệp vụ (`lo_trinh.py`) không gọi `input()`, `print()`: báo lỗi bằng `ValueError`, `main.py` bắt và in `Lỗi: <thông báo>` nên chương trình không dừng.

## 2. Luồng chương trình

```
route = make_route()
lặp mãi:
    in menu chính; đọc lựa chọn
    thử:
        1: in lộ trình
        2: pos = read_pos; đọc tên; k = insert_stop(route, pos, tên); in "Đã chèn vào vị trí <pos> (dịch <k> điểm)."
        3: pos = read_pos; (tên, k) = remove_stop(route, pos); in "Đã xóa <tên> (dịch <k> điểm)."
        4: đọc thao tác
             1 -> s = reverse_route(route); in "Đã đảo ngược (s lần đổi chỗ)."
             2 -> k = read_pos; s = rotate_route(route, k); in "Đã xoay (s lần đổi chỗ)."
             khác -> in "Lựa chọn không hợp lệ."
        5: in lời chào; thoát vòng lặp
        khác: in thông báo menu chính sai
    bắt ValueError: in "Lỗi: <thông báo>"
    bắt EOFError (hết dữ liệu nhập): thoát

insert_stop(route, pos, tên):          # dịch từ CUỐI về
    kiểm tra pos, tên; thêm một ô ở cuối; dịch = 0
    chỉ_số = n (ô cuối mới)
    khi chỉ_số > pos-1: route[chỉ_số] = route[chỉ_số-1]; chỉ_số -= 1; dịch += 1
    route[pos-1] = tên; trả về dịch

remove_stop(route, pos):               # dịch từ TRƯỚC ra sau
    kiểm tra pos; lưu tên route[pos-1]
    với chỉ_số từ pos-1 đến n-2: route[chỉ_số] = route[chỉ_số+1]; dịch += 1
    pop() ô cuối; trả về (tên, dịch)

reverse_range(route, i, j): trái = i, phải = j; khi trái < phải: hoán đổi, trái++, phải--, đếm++
rotate_route(route, k): kiểm tra k; nếu k = 1 trả về 0
    đảo [0..k-2]; đảo [k-1..n-1]; đảo [0..n-1]; trả về tổng số lần đổi chỗ
```

Vì sao chiều dịch quan trọng: khi chèn, nếu dịch từ đầu (route[i+1] = route[i]) thì điểm đầu bị chép lan ra cả đoạn và các điểm sau bị ghi đè mất; phải dịch từ cuối về. Khi xóa thì ngược lại: đi từ trước ra sau để điểm sau lấp vào chỗ trống, chưa bị ghi đè khi chưa được chép.

## 3. Số điểm phải dịch

Gọi n là số điểm trước khi thao tác, p là vị trí (1 đến n+1 khi chèn, 1 đến n khi xóa).

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n | n - p + 1 (ví dụ n = 5, p = 2: dịch 4) | 0 (p = n + 1) | O(n) trường hợp xấu và trung bình; O(1) khi chèn cuối |
| Xóa | n - 1 | n - p (ví dụ n = 5, p = 3: dịch 2) | 0 (p = n) | O(n) trường hợp xấu và trung bình; O(1) khi xóa cuối |

Vì thế chèn hoặc xóa liên tục ở đầu một lộ trình hàng trăm nghìn điểm là rất tốn (mỗi lần O(n)), còn thêm hoặc bớt ở cuối thì gần như miễn phí.

## 4. Xoay bằng ba lần đảo

Năm điểm mẫu, k = 3 (bắt đầu từ Nhà thờ Đức Bà). Ký hiệu: Kho, Chợ, Nhà thờ, Landmark, Thảo Điền.

| Bước | Lộ trình sau bước | Số lần đổi chỗ |
|---|---|---|
| Ban đầu | Kho, Chợ, Nhà thờ, Landmark, Thảo Điền | 0 |
| Đảo đoạn đầu (chỉ số 0..1) | Chợ, Kho, Nhà thờ, Landmark, Thảo Điền | 1 |
| Đảo đoạn sau (chỉ số 2..4) | Chợ, Kho, Thảo Điền, Landmark, Nhà thờ | 1 |
| Đảo cả list (0..4) | Nhà thờ, Landmark, Thảo Điền, Kho, Chợ | 2 |

Tổng 4 lần đổi chỗ; kết quả đúng là lộ trình bắt đầu từ điểm thứ 3.

**Vì sao ba lần đảo cho đúng kết quả:** chia lộ trình thành hai đoạn A (các điểm trước điểm k, cần dời xuống cuối) và B (từ điểm k trở đi). Cần đạt B rồi A. Đảo từng đoạn cho ra rev(A) rev(B). Đảo cả list: rev(rev(A) rev(B)) = rev(rev(B)) rev(rev(A)) = B A, vì đảo một dãy ghép hai đoạn thì thứ tự hai đoạn đổi chỗ và mỗi đoạn lại đảo trở về chiều cũ. Ở ví dụ, A = (Kho, Chợ), B = (Nhà thờ, Landmark, Thảo Điền), kết quả B A đúng như bảng.

**Số lần đổi chỗ theo n:** mỗi lần đảo một đoạn dài L tốn L // 2 lần đổi chỗ. Tổng = (k-1)//2 + (n-k+1)//2 + n//2, xấp xỉ n/2 + n/2 = n (đoạn đầu và đoạn sau cộng lại dài n; cộng thêm lần đảo cả list n/2 nữa nên còn không quá n). Với n = 200.000, k = 100.001: 50.000 + 50.000 + 100.000 = 200.000 lần đổi chỗ, tức O(n) thời gian.

**Bộ nhớ phụ so với cắt lát:** ba lần đảo chỉ dùng vài biến chỉ số (trái, phải, đếm), tức O(1) bộ nhớ phụ và không tạo list mới. Cách cắt lát `route[k-1:] + route[:k-1]` tạo hai lát và một list ghép mới, tức O(n) bộ nhớ phụ (với 200.000 điểm là thêm hàng trăm nghìn tham chiếu), chưa kể phải gán lại ngược vào list cũ.