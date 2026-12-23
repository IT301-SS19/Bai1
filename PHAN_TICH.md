# PHÂN TÍCH LỖI - BÀI 05 (len_xe.py)

## 1. Chạy tay mã hiện tại trên kịch bản mặc định

Đầu vào ban đầu:
- `app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]`
- `counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]`

| Vòng lặp | `app` (trước khi xử lý) | `counter` (trước khi xử lý) | Cặp được so sánh | Kết quả so sánh | `result` (sau khi xử lý) |
|---|---|---|---|---|---|
| 1 | `[("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]` | `[("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]` | `("07:05", "V512") <= ("07:05", "V108")` | `False` (vì `"V512" > "V108"`) | `["V108"]` |
| 2 | `[("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]` | `[("07:40", "V220"), ("09:10", "V305")]` | `("07:05", "V512") <= ("07:40", "V220")` | `True` | `["V108", "V512"]` |
| 3 | `[("07:20", "V430"), ("08:00", "V601")]` | `[("07:40", "V220"), ("09:10", "V305")]` | `("07:20", "V430") <= ("07:40", "V220")` | `True` | `["V108", "V512", "V430"]` |
| 4 | `[("08:00", "V601")]` | `[("07:40", "V220"), ("09:10", "V305")]` | `("08:00", "V601") <= ("07:40", "V220")` | `False` | `["V108", "V512", "V430", "V220"]` |
| 5 | `[("08:00", "V601")]` | `[("09:10", "V305")]` | `("08:00", "V601") <= ("09:10", "V305")` | `True` | `["V108", "V512", "V430", "V220", "V601"]` |

Sau vòng `while`, `app` rỗng (`[]`), `counter` còn `[("09:10", "V305")]`.
- **Vòng `for` thứ nhất**: `for time, code in app:` → `app` rỗng nên không thêm phần tử nào.
- **Vòng `for` thứ hai**: `for time, code in app:` → lặp lại `app` (vẫn rỗng) nên không thêm phần tử nào. `counter` không được duyệt.

Kết thúc hàm: `result = ["V108", "V512", "V430", "V220", "V601"]`.

---

## 2. Vì sao `V108` lên trước `V512`?

- Điều kiện `app[0] <= counter[0]` so sánh **toàn bộ hai tuple** theo thứ tự từ trái sang phải.
- Khi giờ đặt bằng nhau (`"07:05" == "07:05"`), Python tiếp tục so sánh phần tử thứ hai là **mã vé**.
- Vì chuỗi `"V108" < "V512"`, biểu thức `("07:05", "V512") <= ("07:05", "V108")` trả về `False`, khiến vé quầy `V108` được chọn trước vé ứng dụng `V512`.
- **Cách sửa**: chỉ so sánh phần tử giờ đặt:
  ```python
  if app[i][0] <= counter[j][0]:
  ```

---

## 3. Dòng nào làm `V305` bị bỏ lại?

- Dòng bị lỗi là **vòng `for` thứ hai**:
  ```python
  for time, code in app:
      result.append(code)
  ```
  Đáng lẽ phải duyệt `counter` để nối phần vé còn lại của quầy vào `result`.
- **Vì sao lỗi này không lộ ra khi quầy hết vé trước ứng dụng?**
  Khi `counter` hết trước, phần vé còn lại nằm ở `app`. Vòng `for` thứ nhất duyệt `app` đã thêm đủ các vé còn lại đó, còn `counter` đã rỗng nên dù vòng `for` thứ hai có duyệt `app` hay `counter` thì kết quả vẫn không thiếu vé (vì cả hai đã được xử lý).

---

## 4. Vì sao dòng in cuối ra `0` và `1`, và vì sao vé còn lại ở quầy là `V305`?

- Mã hiện tại dùng `app.pop(0)` và `counter.pop(0)`, trực tiếp **xóa phần tử khỏi hai list đầu vào**.
- Sau khi vòng `while` kết thúc, `app` đã bị rút hết 3 phần tử nên `len(app) == 0`.
- `counter` đã bị rút 2 phần tử (`V108`, `V220`), còn lại đúng 1 phần tử chưa được lấy là `("09:10", "V305")` nên `len(counter) == 1`.
- **Viết lại bằng hai chỉ số `i`, `j`**:
  ```python
  i = 0
  j = 0
  while i < len(app) and j < len(counter):
      if app[i][0] <= counter[j][0]:
          result.append(app[i][1])
          i += 1
      else:
          result.append(counter[j][1])
          j += 1
  while i < len(app):
      result.append(app[i][1])
      i += 1
  while j < len(counter):
      result.append(counter[j][1])
      j += 1
  ```
- **Vì sao `pop(0)` chậm?** Với một list dài `n`, mỗi lần gọi `pop(0)` phải dời toàn bộ `n - 1` phần tử phía sau sang trái 1 vị trí, tốn **O(n)** bước. Dùng chỉ số `i += 1` / `j += 1` chỉ tốn **O(1)** bước mỗi lần.

---

## 5. Ánh xạ mỗi lỗi với các bước (B1–B5) của giải thuật trộn

| Lỗi trong mã hiện tại | Bước tương ứng |
|---|---|
| So sánh cả tuple `app[0] <= counter[0]` thay vì chỉ so giờ đặt | **B2**: So sánh hai phần tử hiện tại theo đúng tiêu chí |
| Dùng `app.pop(0)` / `counter.pop(0)` làm thay đổi list gốc thay vì tăng chỉ số | **B3**: Dời chỉ số của bên vừa được chọn (và giữ nguyên list đầu vào) |
| Vòng `for` cuối lặp lại `app` thay vì duyệt `counter` | **B5**: Nối phần còn lại của bên còn vé |

---

## 6. Số phép so sánh và độ phức tạp thời gian sau khi sửa

- Trên kịch bản mặc định (`app` có 3 vé, `counter` có 3 vé), hàm thực hiện **5 phép so sánh giờ đặt** trong vòng `while`:
  1. `07:05 <= 07:05` → lấy `V512` (`i = 1, j = 0`)
  2. `07:20 <= 07:05` → lấy `V108` (`i = 1, j = 1`)
  3. `07:20 <= 07:40` → lấy `V430` (`i = 2, j = 1`)
  4. `08:00 <= 07:40` → lấy `V220` (`i = 2, j = 2`)
  5. `08:00 <= 09:10` → lấy `V601` (`i = 3, j = 2`) → dừng vòng `while`, nối `V305`.
- **Độ phức tạp thời gian**: Gọi `m = len(app)` và `n = len(counter)`. Hàm duyệt mỗi phần tử của `app` và `counter` đúng 1 lần nên độ phức tạp thời gian là **O(m + n)**.

---

## 7. Nếu quy định đổi thành "cùng giờ thì khách quầy lên trước"

Cần sửa đúng **1 ký tự** trong điều kiện so sánh:
- Đổi `<=` thành `<` (bỏ ký tự `=`):
  ```python
  if app[i][0] < counter[j][0]:
  ```
  Khi giờ đặt bằng nhau, điều kiện `<` trả về `False`, hàm sẽ chọn vé ở `counter` lên trước.

---

## 8. Bốn bộ dữ liệu thử nghiệm

| STT | Kịch bản | `app` | `counter` | Kết quả mong đợi | Kết quả thật |
|---|---|---|---|---|---|
| 1 | Một nguồn rỗng (`app` rỗng) | `[]` | `[("07:00", "V101"), ("07:30", "V102")]` | `["V101", "V102"]` | `["V101", "V102"]` |
| 2 | Cùng giờ ở đầu hai list | `[("07:00", "V900"), ("08:00", "V800")]` | `[("07:00", "V100"), ("08:00", "V200")]` | `["V900", "V100", "V800", "V200"]` | `["V900", "V100", "V800", "V200"]` |
| 3 | Quầy còn nhiều vé khi ứng dụng hết | `[("07:00", "V501")]` | `[("07:10", "V101"), ("07:20", "V102"), ("07:30", "V103")]` | `["V501", "V101", "V102", "V103"]` | `["V501", "V101", "V102", "V103"]` |
| 4 | Ứng dụng còn nhiều vé khi quầy hết | `[("07:10", "V501"), ("07:20", "V502"), ("07:30", "V503")]` | `[("07:00", "V101")]` | `["V101", "V501", "V502", "V503"]` | `["V101", "V501", "V502", "V503"]` |
