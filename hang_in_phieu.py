"""Tối ưu hàng in phiếu giao hàng ở kho Tiki."""

from collections import deque


def print_order_slow(commands):
    """Có sẵn. Bản cũ đang chạy. commands: list chuỗi "ADD <mã>", "URGENT <mã>", "PRINT". Trả về (list mã đã in theo thứ tự, list mã còn chờ từ đầu đến cuối hàng)."""
    waiting = []
    printed = []
    for command in commands:
        parts = command.split()
        if parts[0] == "ADD":
            if parts[1] not in waiting:
                waiting = waiting + [parts[1]]
        elif parts[0] == "URGENT":
            if parts[1] not in waiting:
                waiting.insert(0, parts[1])
        elif parts[0] == "PRINT":
            if len(waiting) > 0:
                printed = printed + [waiting.pop(0)]
    return printed, waiting


def print_order_fast(commands):
    """Cùng kết quả với print_order_slow cho mọi commands; 200.000 lệnh chạy dưới 1 giây; không sửa commands."""
    waiting = deque()
    in_queue = set()
    printed = []

    for command in commands:
        parts = command.split()
        op = parts[0]
        if op == "ADD":
            code = parts[1]
            if code not in in_queue:
                waiting.append(code)
                in_queue.add(code)
        elif op == "URGENT":
            code = parts[1]
            if code not in in_queue:
                waiting.appendleft(code)
                in_queue.add(code)
        elif op == "PRINT":
            if waiting:
                code = waiting.popleft()
                in_queue.remove(code)
                printed.append(code)

    return printed, list(waiting)


def print_summary(commands):
    """Dùng print_order_fast, trả về "In <a> phiếu, còn chờ <b>: <mã1>, <mã2>, ..." hoặc "In <a> phiếu, còn chờ 0"."""
    printed, waiting = print_order_fast(commands)
    if waiting:
        return f"In {len(printed)} phiếu, còn chờ {len(waiting)}: {', '.join(waiting)}"
    return f"In {len(printed)} phiếu, còn chờ 0"


if __name__ == "__main__":
    commands = ["ADD TK1", "ADD TK2", "URGENT TK9", "ADD TK1", "URGENT TK8", "PRINT", "PRINT", "ADD TK8", "PRINT", "PRINT"]
    print(print_order_slow(commands))
    print(print_order_fast(commands))
    print(print_summary(commands))
    print(print_summary(["PRINT", "ADD TK5", "PRINT"]))
