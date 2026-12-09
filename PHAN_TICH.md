# Phân tích và thiết kế: tối ưu hàng in phiếu

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `print_order_fast(commands)` | `commands: list[str]` gồm các chuỗi `"ADD <mã>"`, `"URGENT <mã>"`, `"PRINT"` | `(printed, waiting)` với `printed: list[str]` (mã đã in theo thứ tự), `waiting: list[str]` (mã còn chờ từ đầu đến cuối hàng) | `commands` rỗng `[]` hoặc chỉ có `"PRINT"` khi hàng rỗng → `([], [])`; nhiều `URGENT` → `URGENT` sau lên đầu trước; `URGENT` mã đang chờ → bỏ qua; in xong rồi `ADD`/`URGENT` lại → được nhận lại; không sửa `commands` |
| `print_summary(commands)` | `commands: list[str]` | `"In <a> phiếu, còn chờ <b>: <mã1>, <mã2>, ..."` | Khi còn chờ `0` phiếu (hàng rỗng hoặc đã in hết) → `"In <a> phiếu, còn chờ 0"` |

## 2. Các thao tác của print_order_slow

Gọi $n$ là số phiếu đang chờ trong `waiting`, $p$ là số phiếu đã in trong `printed`, $m$ là tổng số lệnh.

| Thao tác | Việc làm | Chi phí | Big-O |
|---|---|---|---|
| `parts[1] not in waiting` | Duyệt tuần tự `waiting` để kiểm tra mã đã có chưa | Tối đa $n$ phép so sánh | $O(n)$ |
| `waiting = waiting + [parts[1]]` | Tạo list mới, chép toàn bộ $n$ phần tử cũ + 1 phần tử mới | Chép $n + 1$ tham chiếu | $O(n)$ |
| `waiting.insert(0, parts[1])` | Dịch toàn bộ $n$ phần tử sang phải 1 vị trí để chèn đầu | Dịch $n$ tham chiếu | $O(n)$ |
| `waiting.pop(0)` | Lấy phần tử đầu và dịch $n - 1$ phần tử còn lại sang trái | Dịch $n - 1$ tham chiếu | $O(n)$ |
| `printed = printed + [waiting.pop(0)]` | Tạo list mới, chép toàn bộ $p$ phần tử đã in + 1 phần tử mới | Chép $p + 1$ tham chiếu | $O(p)$ |

Với $m$ lệnh, trong trường hợp xấu nhất ($n, p$ tỉ lệ với $m$), mỗi lệnh tốn $O(m)$ nên cả hàm `print_order_slow` có độ phức tạp **$O(m^2)$**.

## 3. Thiết kế print_order_fast

- Thay `waiting` (list) bằng `collections.deque()` để:
  - `ADD <mã>`: dùng `waiting.append(code)` ($O(1)$) thay cho `waiting + [code]`.
  - `URGENT <mã>`: dùng `waiting.appendleft(code)` ($O(1)$) thay cho `waiting.insert(0, code)`.
  - `PRINT`: dùng `waiting.popleft()` ($O(1)$) thay cho `waiting.pop(0)`.
- Dùng thêm tập hợp `in_queue = set()` để kiểm tra "mã đang chờ" (`code not in in_queue`) trong $O(1)$ trung bình thay vì duyệt `waiting` ($O(n)$).
  - Khi `ADD` hoặc `URGENT` thành công: thêm `code` vào `in_queue`.
  - Khi `PRINT` một phiếu: lấy `code = waiting.popleft()`, xóa `code` khỏi `in_queue` (`in_queue.remove(code)`), và thêm vào `printed.append(code)` ($O(1)$). Nhờ xóa khỏi `in_queue`, mã đã in có thể được `ADD`/`URGENT` lại sau đó.
- Cuối hàm, chuyển `deque` sang `list` bằng `list(waiting)` một lần duy nhất ($O(n)$) để trả về đúng kiểu `(list, list)`.

## 4. Chạy tay kịch bản chạy thử

Kịch bản: `["ADD TK1", "ADD TK2", "URGENT TK9", "ADD TK1", "URGENT TK8", "PRINT", "PRINT", "ADD TK8", "PRINT", "PRINT"]`

| Lệnh | Hàng chờ (`waiting`) | Mã đang chờ (`in_queue`) | Đã in (`printed`) |
|---|---|---|---|
| `ADD TK1` | `['TK1']` | `{'TK1'}` | `[]` |
| `ADD TK2` | `['TK1', 'TK2']` | `{'TK1', 'TK2'}` | `[]` |
| `URGENT TK9` | `['TK9', 'TK1', 'TK2']` | `{'TK1', 'TK2', 'TK9'}` | `[]` |
| `ADD TK1` | `['TK9', 'TK1', 'TK2']` (bỏ qua) | `{'TK1', 'TK2', 'TK9'}` | `[]` |
| `URGENT TK8` | `['TK8', 'TK9', 'TK1', 'TK2']` | `{'TK1', 'TK2', 'TK8', 'TK9'}` | `[]` |
| `PRINT` | `['TK9', 'TK1', 'TK2']` | `{'TK1', 'TK2', 'TK9'}` | `['TK8']` |
| `PRINT` | `['TK1', 'TK2']` | `{'TK1', 'TK2'}` | `['TK8', 'TK9']` |
| `ADD TK8` | `['TK1', 'TK2', 'TK8']` | `{'TK1', 'TK2', 'TK8'}` | `['TK8', 'TK9']` |
| `PRINT` | `['TK2', 'TK8']` | `{'TK2', 'TK8'}` | `['TK8', 'TK9', 'TK1']` |
| `PRINT` | `['TK8']` | `{'TK8'}` | `['TK8', 'TK9', 'TK1', 'TK2']` |

## 5. Độ phức tạp

| Bản | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `print_order_slow` | $O(m^2)$ | $O(m)$ |
| `print_order_fast` | $O(m)$ | $O(m)$ |

## Nghiên cứu mở rộng

`heapq` và hàng đợi ưu tiên:
- `heapq` trong thư viện chuẩn Python cài đặt **min-heap** (phần tử nhỏ nhất luôn ở đỉnh `heap[0]`), hỗ trợ `heappush` và `heappop` trong $O(\log n)$.
- Để phiếu có mức ưu tiên cao (từ 1 đến 5) in trước, và cùng mức thì đến trước in trước (FIFO), ta lưu tuple `(-priority, seq, code)` với `seq` là số thứ tự tăng dần khi thêm phiếu. Nhờ `-priority`, mức 5 thành `-5` (nhỏ nhất) nên ra trước; khi cùng `priority`, `seq` nhỏ hơn (đến trước) sẽ ra trước.

| n | `heapq` (giây) | `list + insort` (giây) |
|---|---|---|
| 25.000 | `0.023522` | `0.078998` |
| 50.000 | `0.084807` | `0.200349` |
| 100.000 | `0.142458` | `0.806134` |

Phiên bản Python và máy đo: Python `3.11.9` (AMD64, Intel64 Family 6 Model 154 Stepping 4, GenuineIntel).

Giải thích:
- Khi `n` gấp đôi (từ `50.000` lên `100.000`):
  - `heapq` chậm đi khoảng **1,68 lần** (theo lý thuyết $O(n \log n)$ thì tăng khoảng $2 \cdot \frac{\log(2n)}{\log n} \approx 2{,}1$ lần).
  - `list + bisect.insort` chậm đi khoảng **4,02 lần** (gấp 4 lần). Lý do: tuy `bisect.insort` tìm vị trí chèn bằng tìm kiếm nhị phân mất $O(\log n)$, nhưng thao tác chèn vào giữa `list` vẫn phải dịch chuyển trung bình $n/2$ phần tử sang phải ($O(n)$), nên tổng chi phí cho $n$ lần chèn là $O(n^2)$ — khi $n$ tăng gấp đôi thì thời gian tăng khoảng $2^2 = 4$ lần.

Nguồn đã đọc:
1. Python Standard Library Documentation — `heapq` (Heap queue algorithm): https://docs.python.org/3/library/heapq.html
2. Python Standard Library Documentation — `bisect` (Array bisection algorithm): https://docs.python.org/3/library/bisect.html
