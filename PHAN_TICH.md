# Phân tích và thiết kế: bảng thi đua tài xế

## 1. Input / Output


| Hàm            | Đầu vào (kiểu dữ liệu)    | Trả về khi hợp lệ                                                                  | Trả về trong các bẫy                                                                                            |
| --------------- | ------------------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `valid_drivers` | drivers(str)                    | List hợp lệ, List thông báo                                                        | Bản ghi lỗi: "Bỏ qua (mã): (Điểm 5.5/số chuyến âm)"                                                       |
| `rank_drivers`  | drivers(str), rule(str)         | List mã theo quy tắc                                                                 | Quy tắc và k ở biên:"Quy tắc không hợp lệ: (quy tắc)                                                       |
| `board`         | drivers(str), rule(str), k(int) | Danh sách "1. TX098 Hưng 4.9 điểm, 61 chuyến", rồi nối các dòng "Bỏ qua ..." | - Quy tắc sai: "Quy tắc không hợp lệ: (quy tắc)"<br />- k <= 0: "Bỏ qua"<br />- k > số tài xế: lấy hết |

## 2. Khóa cho quy tắc thi đua

* Thứ tự cần: điểm giảm dần, rồi số chuyến giảm dần, rồi mã tăng dần
* Khóa một lượt: (-điểm, -chuyến, mã), xếp tăng dần
* Đổi dấu được vì điểm và số chuyến là số: số càng lớn thì sau khi đổi dấu càng nhỏ, nên đứng đầu. Mã là chuỗi nên không đổi dấu được, nhưng mã vốn cần tăng dần nên giữ nguyên
* Cả ba tiêu chí cùng chiều tăng nên một lượt sorted là đủ. Không dùng reverse=True vì nó đảo luôn cả mã

## 3. Danh bạ bằng hai lượt

- Lượt 1: xếp theo mã tăng dần
- Lượt 2: xếp theo tên giảm dần
- Mã xếp trước, tên xếp sau, vì sorted ổn định: lượt sau quyết định thứ tự chính, lượt trước giữ thứ tự trong nhóm cùng tên


| Lượt | Khóa      | Thứ tự sau lượt                      |
| ------ | ---------- | ---------------------------------------- |
| 1      | mã tăng  | TX098, TX117, TX150, TX204, TX221, TX309 |
| 2      | tên giảm | TX221, TX150, TX204, TX309, TX117, TX098 |

Nếu dùng reverse=True với khóa (tên, mã), mã cũng bị đảo, hai tài xế Minh thành TX204 rồi TX150. Kết quả sai: TX221, TX204, TX150, TX309, TX117, TX098

## 4. Giải thuật board và lưu đồ

* B1: chuẩn hóa quy tắc
* B2: quy tắc không thuộc hai quy tắc cho phép thì trả list một dòng báo lỗi, dừng
* B3: lọc bản ghi lỗi, được list hợp lệ và list thông báo "Bỏ qua"
* B4: xếp list hợp lệ theo quy tắc.
* B5: lấy min(k, số tài xế) tài xế đầu, mỗi người ghép thành một dòng có hạng
* B6: trả các dòng hạng, nối các dòng "Bỏ qua" ở cuối

Lưu đồ:

```
Bắt đầu -> chuẩn hóa quy tắc
  -> quy tắc hợp lệ? -- không --> trả [thông báo lỗi]
        | có
  -> lọc bản ghi lỗi -> xếp theo quy tắc
  -> lấy min(k, n) dòng đầu, ghép "hạng. mã tên điểm, chuyến"
  -> nối các dòng "Bỏ qua" -> trả kết quả
```

## 5. Bộ dữ liệu thử


| Đầu vào | Kết quả mong đợi                                                   | Kết quả chạy thật                                                                                 |
| ---------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 1          | board(mẫu, "thi đua", 4)                                             | TX098, TX117, TX150, TX204 theo thứ tự đó (TX150 trước TX204), rồi "Bỏ qua TX999: điểm 5.5" |
| 2          | rank_drivers(sáu hợp lệ, "danh bạ")                                | [TX221, TX150, TX204, TX309, TX117, TX098]                                                            |
| 3          | board([("TX001","An",-1,4.0), ("TX002","Bình",10,4.0)], "thi đua", 5 | 1. TX002 Bình 4.0 điểm, 10 chuyến, rồi "Bỏ qua TX001: số chuyến -1"                           |
| 4          | board(mẫu, " THI ĐUA ", 0)                                           | ["Bỏ qua TX999: điểm 5.5"]                                                                         |
| 4          | board(mẫu, "doanh thu", 3)                                            | ["Quy tắc không hợp lệ: doanh thu"]                                                               |
| 4          | board(mẫu, "thi đua", 99)                                            | 6 dòng hạng rồi 1 dòng "Bỏ qua (tổng 7 dòng)"                                                  |
| 5          | Sao chép mẫu, gọi board và rank_drivers, so sánh với bản sao | Bằng nhau (list không đổi)                                                                        |
| 5          | 5.000 tài xế,rank_drivers(..., "danh bạ")                           | Xong dưới 1 giây                                                                                   |

## 6. Độ phức tạp

rank_driver(thi đua)

- Thời gian: O(n log n)
- Bộ nhớ phụ: O(n)

rank_driver(danh bạ)

- Thời gian: O(n log n)
- Bộ nhớ phụ: O(n)

board()

- Thời gian: O(n log n)
- Bộ nhớ phụ:O(n)
