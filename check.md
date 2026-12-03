# Tóm tắt phân tích: Đọc số tiền

## 1. Input/Output

| Hàm | Input | Trường hợp thường | Khi sai |
|---|---|---|---|
| `digits_value(digits)` | `str` | `"2024"` → `2024`, `"007"` → `7` | `""` hoặc có ký tự khác chữ số → `None` |
| `parse_amount(text)` | `str` | `"1.234.567đ"` → `1234567` | sai định dạng → `None` |
| `total_amounts(texts)` | `list[str]` | `(tổng các dòng hợp lệ, số dòng sai)` | không báo lỗi, dòng sai được đếm |

Theo bẫy:

- **Bẫy 1:** `" 20.000 đ "` → `20000`; `"đ"` → `None`.
- **Bẫy 2:** `"1.23.456"`, `"1234.567"`, `".500"`, `"1.000."`, `"1..000"` → `None`.
- **Bẫy 3:** `"12a"`, `"-5.000"`, `"5,000"` → `None`.
- **Bẫy 4:** `""` → `None`; `"0"` → `0`.
- **Bẫy 5:** `["120.000đ", "85.500", "abc", "1.000.000đ"]` → `(1205500, 1)`; `[]` → `(0, 0)`.

## 2. Ba câu hỏi đệ quy

**`digits_value`**

1. **Cơ sở:** chuỗi một chữ số thì trả về vị trí của nó trong `DIGITS`; chuỗi rỗng hoặc có ký tự lạ thì trả về `None`.
2. **Phần ghép:** giá trị = giá trị phần bỏ chữ số cuối × 10 + chữ số cuối. `"305"` = `30` × 10 + `5`.
3. **Tiến về cơ sở:** mỗi lần gọi trên `digits[:-1]`, ngắn hơn một ký tự, cuối cùng còn một ký tự.

**`total_amounts`**

1. **Cơ sở:** list rỗng trả về `(0, 0)`.
2. **Phần ghép:** lấy kết quả của `texts[1:]`, cộng thêm dòng đầu nếu hợp lệ, hoặc tăng số dòng sai thêm 1.
3. **Tiến về cơ sở:** mỗi lần gọi trên `texts[1:]`, ngắn hơn một dòng.

## 3. Chạy tay `digits_value("305")`

| Lời gọi | Chuỗi | Chữ số cuối | Phần còn lại | Giá trị trả về khi quay lên |
|---|---|---|---|---|
| 1 | `"305"` | 5 | `"30"` | 30 × 10 + 5 = **305** |
| 2 | `"30"` | 0 | `"3"` | 3 × 10 + 0 = **30** |
| 3 | `"3"` | 3 | `""` | **3** (cơ sở) |

**Ký tự lạ:** `"3a5"` gọi tiếp tới `"3a"`, tầng này có chữ số cuối là `a` nên trả về `None` ngay. Tầng trên nhận `rest_value = None` nên trả về `None`, rồi cứ thế lên tới tầng đầu. Mỗi tầng phải kiểm tra `None` trước khi tính `× 10 + chữ số cuối`, nếu không sẽ báo `TypeError`. Ký tự lạ ở đâu cũng bị phát hiện, vì lần lượt mỗi ký tự đều trở thành chữ số cuối của một tầng.

## 4. Các bước trong `parse_amount`

1. **Bỏ khoảng trắng hai đầu** (`strip()`), vì chữ `đ` có thể đứng trước khoảng trắng cuối.
2. **Bỏ một chữ `đ` ở cuối nếu có**, rồi bỏ khoảng trắng trước nó. Phải làm trước khi kiểm tra nhóm, vì `đ` không phải chữ số và sẽ làm nhóm cuối bị coi là sai. Chỉ bỏ một chữ, nên `"5.000đđ"` vẫn là `None`.
3. **Tách theo dấu chấm.** Không có dấu chấm thì đọc thẳng cả chuỗi (`"50000"` hợp lệ).
4. **Kiểm tra từng nhóm:** nhóm đầu dài 1 đến 3 ký tự, các nhóm sau đúng 3 ký tự, và mọi nhóm chỉ gồm chữ số.
5. **Ghép số:** `kết quả × 1000 + giá trị nhóm`.

Cần kiểm tra độ dài nhóm vì `digits_value("23")` cho kết quả hợp lệ, nên `"1.23.456"` sẽ bị đọc thành `123456` nếu chỉ dựa vào chữ số.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

- **Bỏ chữ số cuối:** `giá trị = giá trị phần còn lại × 10 + chữ số cuối`. Không cần biết thêm gì.
- **Bỏ chữ số đầu:** `giá trị = chữ số đầu × 10^(độ dài phần còn lại) + giá trị phần còn lại`. Phải biết **độ dài phần còn lại** để tính lũy thừa của 10, nên tốn thêm bước tính.

## 6. Bộ dữ liệu thử

Kết quả mong đợi tính tay trước, kết quả chạy thật khớp từng dòng (đã chạy cùng 52 phép thử).

| Bẫy | Đầu vào | Mong đợi | Chạy thật |
|---|---|---|---|
| 1 | `" 20.000 đ "` | `20000` | `20000` |
| 1 | `"đ"` | `None` | `None` |
| 2 | `"1.23.456"` | `None` | `None` |
| 2 | `"1234.567"` | `None` | `None` |
| 3 | `"5,000"` | `None` | `None` |
| 3 | `"12a"` | `None` | `None` |
| 4 | `""` | `None` | `None` |
| 4 | `"0"` | `0` | `0` |
| 5 | `["120.000đ", "85.500", "abc", "1.000.000đ"]` | `(1205500, 1)` | `(1205500, 1)` |
| 5 | `[]` | `(0, 0)` | `(0, 0)` |

## 7. Độ phức tạp

| Hàm | Số lời gọi / bước | Ghi chú |
|---|---|---|
| `digits_value` | d lời gọi, **O(d)** | mỗi lời gọi cắt lát `digits[:-1]`, tổng sao chép d(d−1)/2 ký tự nên thời gian thực là O(d²); d chỉ cỡ vài chục |
| `total_amounts` | n lời gọi, **O(n·d)** | mỗi dòng đọc O(d); cắt lát `texts[1:]` thêm O(n²) phần tử sao chép, không đáng kể với vài chục đến vài trăm dòng |

Đệ quy giới hạn độ sâu: `total_amounts` chạy được với 900 dòng, trên khoảng 1.000 dòng Python sẽ báo `RecursionError`. Đề nói tối đa vài chục thành viên nên không ảnh hưởng.