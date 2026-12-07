# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

Xét danh sách 6 phần tử `["A", "B", "C", "D", "E", "F"]` ($n = 6$):

- **`pop(0)`:** Xóa `"A"` tại chỉ số `0` $\rightarrow$ 5 phần tử sau dồn sang trái: `B -> [0]`, `C -> [1]`, `D -> [2]`, `E -> [3]`, `F -> [4]`.
- **`pop(5)`:** Xóa `"F"` tại chỉ số `5` (cuối danh sách) $\rightarrow$ không có phần tử nào phía sau phải dồn trái.
- **`insert(0, x)`:** Chèn `x` vào đầu tại chỉ số `0` $\rightarrow$ toàn bộ 6 phần tử hiện tại dồn sang phải: `A -> [1]`, `B -> [2]`, `C -> [3]`, `D -> [4]`, `E -> [5]`, `F -> [6]`.
- **`insert(6, x)`:** Chèn `x` vào cuối tại chỉ số `6` $\rightarrow$ 6 phần tử đầu giữ nguyên vị trí, không phần tử nào phải dịch chuyển.

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| `pop(0)` | `B`, `C`, `D`, `E`, `F` (5 phần tử sau chỉ số 0) | `5` | `6` (sai vì dùng `n - i` thay vì `n - i - 1`) |
| `pop(5)` | Không có | `0` | `1` (sai vì `6 - 5 = 1`) |
| `insert(0, x)` | `A`, `B`, `C`, `D`, `E`, `F` (toàn bộ 6 phần tử) | `6` | `5` (sai vì dùng `n - i - 1` thay vì `n - i`) |
| `insert(6, x)` | Không có | `0` | `-1` (sai vì `6 - 6 - 1 = -1`) |

## 2. `pop(-1)`

- **Mã hiện tại tính thế nào:** Mã cũ không quy đổi chỉ số âm `i < 0` sang chỉ số dương mà lắp thẳng `i = -1` vào công thức sai `n - i`, dẫn đến `6 - (-1) = 7` (vô lý vì danh sách chỉ có 6 phần tử).
- **Cách quy đổi đúng:** Với list dài $n$, chỉ số âm $i < 0$ tương ứng với chỉ số dương $i + n$. Cụ thể, `i = -1` trên $n = 6$ phần tử phải được đổi thành `-1 + 6 = 5` (phần tử cuối cùng). Sau đó áp dụng công thức chuẩn `n - i - 1 = 6 - 5 - 1 = 0` tham chiếu phải dịch.

## 3. `insert(99, x)`

- **Vì sao mã hiện tại ra số âm:** Mã cũ kẹp `i = 99` về `n = 6` đúng, nhưng lại áp dụng nhầm công thức của `pop` là `n - i - 1`, nên tính ra `6 - 6 - 1 = -1`. Ngoài ra, mã cũ còn thiếu bước quy đổi chỉ số âm (`if i < 0: i += n`) và thiếu bước kẹp dưới (`if i < 0: i = 0`) cho các trường hợp như `insert(-2, x)` hay `insert(-99, x)`.
- **Kết quả đúng sau khi kẹp và áp công thức chuẩn:** Kẹp `i = 99` về `i = 6`, sau đó áp dụng công thức của `insert` là `n - i = 6 - 6 = 0` tham chiếu phải dịch.

## 4. `queue_cost`: vì sao gấp đôi; công thức đóng

- **Vì sao mã hiện tại lớn gần gấp đôi kết quả đúng:**
  - Mã hiện tại tính `k * shift_cost("pop", n, 0) = k * n` (ví dụ với $n = k = 200.000$, ra $200.000 \times 200.000 = 40.000.000.000$).
  - Sai lầm ở đây là coi độ dài hàng chờ luôn giữ nguyên là $n$ sau mỗi lần phục vụ và nhầm chi phí `pop(0)` là $n$ thay vì $n - 1$. Thực tế, sau mỗi lần `pop(0)`, hàng ngắn đi 1 người: lần phục vụ thứ $t$ ($t = 0, 1, \dots, k - 1$) chỉ còn $n - t$ người trong hàng nên chỉ phải dịch $n - t - 1$ tham chiếu.
- **Công thức đóng cho tổng khi $k = n$ (và tổng quát cho $k \le n$):**
  - Tổng số tham chiếu phải dịch khi phục vụ $k$ người đầu ($k \le n$) là tổng của cấp số cộng $k$ số hạng từ $n - 1$ giảm dần về $n - k$:
    $$S(n, k) = \sum_{t=0}^{k-1} (n - 1 - t) = \frac{k \cdot (2n - k - 1)}{2}$$
  - Khi phục vụ hết cả hàng ($k = n$):
    $$S(n, n) = (n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n - 1)}{2}$$
  - Với $n = 200.000$: $\frac{200.000 \times 199.999}{2} = 19.999.900.000$ (bằng gần một nửa con số $40.000.000.000$ của mã cũ).

## 5. Hàng 200.000 người: `pop(0)` và đảo một lần rồi `pop()`

Với hàng chờ $n = 200.000$ đơn hàng:

| Cách xử lý | Cơ chế hoạt động & Tổng số tham chiếu dịch | Độ phức tạp (Big-O) |
|---|---|---|
| **Cách 1: Phục vụ trực tiếp bằng `pop(0)`** | Mỗi lần lấy đơn ở đầu phải dồn toàn bộ các đơn phía sau lên trên.<br>Tổng số tham chiếu dịch: $\frac{200.000 \times 199.999}{2} = \mathbf{19.999.900.000}$ (~20 tỷ lần dịch tham chiếu). | **$O(n^2)$** |
| **Cách 2: Đảo ngược list 1 lần (`reverse()`) rồi dùng `pop()`** | - Bước 1: Đảo ngược list một lần duy nhất bằng cách hoán đổi từng cặp đầu-cuối $\rightarrow$ dịch đúng $n = \mathbf{200.000}$ tham chiếu.<br>- Bước 2: Gọi `pop()` 200.000 lần ở cuối list $\rightarrow$ dịch **$0$** tham chiếu.<br>Tổng số tham chiếu dịch: $\mathbf{200.000}$ (giảm gần 100.000 lần so với Cách 1). | **$O(n)$** |

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| List rỗng: `shift_cost("pop", 0, 0)` và `queue_cost(0, 3)` | `shift_cost` báo `ValueError("chỉ số không hợp lệ")`; `queue_cost(0, 3)` trả về `0` | Đạt (`ValueError` và `0`) |
| Chỉ số `-n`: `shift_cost("pop", 6, -6)` | `5` (tương đương `pop(0)` trên 6 phần tử) | Đạt (`5`) |
| Insert với chỉ số rất âm: `shift_cost("insert", 6, -99)` | `6` (kẹp về chỉ số `0`, dịch toàn bộ 6 phần tử) | Đạt (`6`) |
| `k` lớn hơn `n`: `queue_cost(5, 9)` | `10` ($4 + 3 + 2 + 1 + 0$, chỉ phục vụ tối đa 5 người hiện có) | Đạt (`10`) |
```[cite: 22, 23, 24, 25]