"""Ước lượng chi phí thao tác trên hàng đơn GrabFood trước khi chạy."""


def shift_cost(op, n, i=None):
    # Số tham chiếu phải dịch khi chạy thao tác op trên list n phần tử (Lesson 03).
    # op: "append", "pop_end" (pop()), "pop" (pop(i)), "insert" (insert(i, x)).
    # i âm tính từ cuối. pop với i ngoài -n đến n - 1: ValueError("chỉ số không hợp lệ").
    # insert với i vượt khỏi khoảng thì kẹp vào 0 hoặc n như list.insert.
    if op in ("append", "pop_end"):
        return 0

    if op == "pop":
        if i is None or not (-n <= i < n):
            raise ValueError("chỉ số không hợp lệ")
        # Quy đổi chỉ số âm sang chỉ số dương tương ứng (0 <= i < n)
        if i < 0:
            i += n
        return n - i - 1

    if op == "insert":
        if i is None:
            raise ValueError("chỉ số không hợp lệ")
        # Quy đổi chỉ số âm trước khi kẹp biên (giống cơ chế list.insert của Python)
        if i < 0:
            i += n
        # Kẹp chỉ số về đoạn [0, n]
        if i < 0:
            i = 0
        elif i > n:
            i = n
        return n - i

    raise ValueError("thao tác không hỗ trợ")


def queue_cost(n, k):
    # Tổng số tham chiếu phải dịch khi phục vụ k người đầu hàng bằng k lần pop(0), hàng ban đầu n người.
    if n <= 0 or k <= 0:
        return 0

    # Nếu k lớn hơn n thì chỉ phục vụ tối đa n người
    served = min(n, k)

    # Mỗi lần pop(0) ở lượt t (t = 0 .. served - 1) dịch (n - 1 - t) tham chiếu.
    # Tổng cấp số cộng: (n - 1) + (n - 2) + ... + (n - served)
    first_shift = n - 1
    last_shift = n - served
    return served * (first_shift + last_shift) // 2


if __name__ == "__main__":
    print("pop(0) trên 6 phần tử:", shift_cost("pop", 6, 0))
    print("pop(-1) trên 6 phần tử:", shift_cost("pop", 6, -1))
    print("insert(2, x) trên 6 phần tử:", shift_cost("insert", 6, 2))
    print("insert(-2, x) trên 6 phần tử:", shift_cost("insert", 6, -2))
    print("insert(99, x) trên 6 phần tử:", shift_cost("insert", 6, 99))
    print("Phục vụ 3 người đầu hàng 5 người:", queue_cost(5, 3))
    print("Phục vụ hết hàng 200.000 người:", queue_cost(200000, 200000))