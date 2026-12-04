# Rà soát RR tuần 23–29/11/2026

**RR chung +12,23R / 319 kèo, ROI +3,8%. Ưu tiên A/B +12,12R / 62 kèo, ROI +19,5%. Thẻ −5,94R / 59 kèo. Chấp góc FT +4,01R / 35 kèo.** Các tổng số khớp khóa tuần. Ba nhóm Elo của thẻ cần nguồn lịch sử để tái lập.

## 1. Tính lại và đối chiếu

Dùng 6 bản chụp Sheet đọc lúc khoảng 10:10 giờ VN ngày 04/12. Dùng giá AT và kết quả BA, 1R/kèo kể cả ở tier C+. Tính kèo nửa theo nửa phần lãi/lỗ. Phân loại theo nhãn thị trường BE và nhận diện mục 30 ở khối riêng của các tab triển khai. CL và EL còn chứa kèo cũ ở dòng 200–239. Nhãn BE giữ đúng thị trường của các dòng này. Chấp góc J1 ở dòng thứ năm mỗi trận.

Bản sao đang ở `a8ddc96`. Quy chuẩn và siêu dữ liệu được đọc từ commit `3c8da27` mà không đổi checkout. SHA-256 rút gọn và mã ở sáu mục siêu dữ liệu cùng là `84d00da6f076`. Dữ liệu được cấp xác nhận đã so toàn văn 6 tab. Bộ đầu vào cục bộ chỉ có vùng kèo nên lần này kiểm được mã lưu, chưa thể tự so từng ký tự ghi chú A1. Bộ kiểm ý nghĩa chạy lại đạt 97 ca. Các tệp mô hình, engine và ca kiểm giống nhau ở hai commit.

### RR chính trừ thẻ

| Nhóm | Bản khóa n / RR | Tính lại n / RR | Đối chiếu |
| --- | --- | --- | --- |
| Ưu tiên A/B | 62 / +12,12 | 62 / +12,12 | KHỚP |
| Không ưu tiên | 257 / +0,11 | 257 / +0,11 | KHỚP |
| TOP | 26 / +5,05 | 26 / +5,05 | KHỚP |
| A | 11 / +2,22 | 11 / +2,22 | KHỚP |
| B | 59 / +11,52 | 59 / +11,52 | KHỚP |
| C+ | 30 / −3,58 | 30 / −3,58 | KHỚP |
| C | 219 / +2,06 | 219 / +2,06 | KHỚP |
| Tổng | 319 / +12,23 | 319 / +12,23 | KHỚP |

**KHỚP** 169T*–138B*–12H và ROI +3,8%. T* gồm thắng đủ và thắng nửa. B* gồm thua đủ và thua nửa. Ưu tiên dùng hai điều kiện đồng thời, tier A/B và nhãn Ưu tiên 1/2. Có 8 dòng tier C vẫn mang nhãn Ưu tiên cũ, tổng −2,49R. Chúng thuộc cột “Không ưu tiên” theo định nghĩa khóa tuần. TOP đọc từ nhãn chốt đầu AY.

### Theo ngày

| Ngày | Tổng cũ → tính lại | Đối chiếu | ƯT A/B cũ → tính lại | Đối chiếu | ROI tổng / ƯT / ngoài ƯT |
| --- | --- | --- | --- | --- | --- |
| 25/11 | 36 / +6,09 → 36 / +6,09 | KHỚP | 11 / +6,50 → 11 / +6,50 | KHỚP | +16,9% / +59,1% / −1,6% |
| 26/11 | 36 / +1,01 → 36 / +1,01 | KHỚP | 11 / +4,36 → 11 / +4,36 | KHỚP | +2,8% / +39,6% / −13,4% |
| 27/11 | 72 / +1,83 → 72 / +1,83 | KHỚP | 18 / −5,25 → 18 / −5,25 | KHỚP | +2,5% / −29,2% / +13,1% |
| 28/11 | 80 / +5,49 → 80 / +5,49 | KHỚP | 10 / +5,43 → 10 / +5,43 | KHỚP | +6,9% / +54,3% / +0,1% |
| 29/11 | 95 / −2,19 → 95 / −2,19 | KHỚP | 12 / +1,08 → 12 / +1,08 | KHỚP | −2,3% / +9,0% / −3,9% |

### Theo giải

| Nhóm | Bản khóa n / RR | Tính lại n / RR | Đối chiếu |
| --- | --- | --- | --- |
| C1 (CL) | 72 / +7,10 | 72 / +7,10 | KHỚP |
| EL | 72 / +1,83 | 72 / +1,83 | KHỚP |
| PL | 50 / +5,75 | 50 / +5,75 | KHỚP |
| LL | 35 / −5,93 | 35 / −5,93 | KHỚP |
| BL | 40 / +0,89 | 40 / +0,89 | KHỚP |
| J1 | 50 / +2,59 | 50 / +2,59 | KHỚP |

### Theo thị trường

| Thị trường | Toàn bộ cũ → tính lại | Đối chiếu | A/B cũ → tính lại | Đối chiếu |
| --- | --- | --- | --- | --- |
| Chấp bàn FT | 71 / +7,40 → 71 / +7,40 | KHỚP | 27 / +4,44 → 27 / +4,44 | KHỚP |
| Tài/Xỉu bàn FT | 71 / +10,98 → 71 / +10,98 | KHỚP | 17 / +3,70 → 17 / +3,70 | KHỚP |
| Góc FT | 71 / −3,49 → 71 / −3,49 | KHỚP | 13 / −0,16 → 13 / −0,16 | KHỚP |
| Góc H1 | 71 / −6,67 → 71 / −6,67 | KHỚP | 10 / +6,95 → 10 / +6,95 | KHỚP |
| Chấp góc FT | 35 / +4,01 → 35 / +4,01 | KHỚP | 3 / −1,19 → 3 / −1,19 | KHỚP |

### Thẻ và kèo bỏ

| Nhóm | Bản khóa n / RR | Chỉ BL/AV n / RR | Đối chiếu | Bổ sung nguồn lịch sử n / RR |
| --- | --- | --- | --- | --- |
| Tổng thẻ | 59 / −5,94 | 59 / −5,94 | KHỚP | — |
| Cân bằng | 21 / +0,82 | 10 / −1,11 | LỆCH | 21 / +0,82 / KHỚP |
| Chênh vừa | 21 / +1,70 | 9 / +2,45 | LỆCH | 21 / +1,70 / KHỚP |
| Quá lệch | 17 / −8,46 | 4 / −0,39 | LỆCH | 17 / −8,46 / KHỚP |
| Tài | 39 / −1,74 | 39 / −1,74 | KHỚP | — |
| Xỉu | 20 / −4,20 | 20 / −4,20 | KHỚP | — |

36 dòng C1/EL (36 / −6,89R) thiếu phân loại BL hoặc cặp Elo dùng được ở AV của chính dòng thẻ. Bổ sung bằng hồ sơ tuần `results/rr_tuan_23-29_tach_the.json` (đối chiếu giải, thứ tự, ngày, giá và RR theo kết quả). Phân bổ bổ sung là 11 cân bằng, 12 chênh vừa, 13 quá lệch. Ba số bản tuần **KHỚP** sau bổ sung. PL riêng 10 kèo +2,49R. Hồ sơ C1/EL có 7 kèo mà cả hai đội ≥1.800 Elo, −1,80R. Không có phân loại trận lớn đầy đủ theo cả derby và trận quyết định. Nhãn riêng “Thẻ ưu tiên” ghi ở AY có 0 kèo. Nhãn Ưu tiên/TOP cũ trên dòng thẻ nằm ngoài RR chính.

- Trong tuần bỏ `LL:159` Betis–Rayo và `LL:164` Málaga–Athletic, cả hai thiếu giá và chưa chấm. Mở rộng đến 04/12 bỏ thêm `PL:259` Chelsea–Palace, Xỉu 5,5 thẻ, vì giá và BA trống trong bản đọc. Tệp sao lưu trước ghi có cửa Tài 4,5 @2,03 và kết quả khác phiên bản nên lấy theo bản đọc đã chỉ định.
- `PL:260` Hull +0,5 ở bản đọc là C+, thắng +0,96R. Bản sao lưu trước ghi là C và có cờ đội hình khác. Dùng nhãn bản đọc trong mọi phân nhóm. Hai dòng thuộc 03/12 và không tác động bản khóa 23–29/11.
- Khoảng 25/11–04/12 có **384 kèo ngoài thẻ đã chấm**, gồm 319 trong tuần, 5 ngày 01/12 và 60 ngày 02–04/12. Có hai dòng thiếu giá trong tuần và ba dòng nếu tính cả giai đoạn. Cả ba cũng thiếu BA.

### Mục 6 của bản khóa, thử mục 8(a)(b)

| Nhóm | Bản khóa n / RR | Tính lại n / RR | Đối chiếu |
| --- | --- | --- | --- |
| A/B bản thử theo AW | 20 / +6,36 | 20 / +6,36 | KHỚP |
| A/B theo nhãn tier cách cũ | 33 / +4,84 | 33 / +4,84 | KHỚP |

So cùng cửa và giá lưu trên **160/175** kèo ngoài thẻ ngày 28–29/11 có cả AW và nhãn cũ. A/B bản thử 20 kèo, +6,36R, ROI +31,8%, z +1,07. A/B cách cũ 33 kèo, +4,84R, ROI +14,7%, z +0,12. Chung 11 kèo +5,22R, vào A/B 9 kèo +1,14R, rời A/B 22 kèo −0,37R. Mười lăm dòng thiếu nhãn cũ gồm hai A/B. Tính mọi A/B theo AW thì **22 kèo +6,51R**, nên dòng 20 kèo của bản khóa cần ghi rõ phạm vi. Tier cũ trong AY là nhãn so sánh của mục 8, còn AW đã chịu các bước hạ sau mục 8. Đây là so sánh hồi cứu ở cửa đã lưu, mẫu A/B nhỏ và có trùng kèo.

## 2. Hiệu quả và từng kèo thua

### z theo A1 mục 26

ΣEV lấy EV lúc chốt trong AY. Dùng số chính xác ở hồ sơ khớp dòng, trận, cửa, mốc, giá và EV hiển thị. Tính p = (1 + EV)/giá, SD theo phương sai A1 và z trên cùng tập có EV. Tổng RR và ROI lấy mọi kèo đã chấm của nhóm. Kèo C1 thiếu EV vẫn nằm trong RR, không điền EV bằng 0. z là chỉ báo, do nhiều cửa cùng trận và A1 dùng phương sai hai kết quả cho cả kèo hoàn/nửa.

| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| Tổng | 319 / +12,23 | +3,8% | 247 | +5,13 | +9,42 | −0,29 |
| Ưu tiên A/B | 62 / +12,12 | +19,5% | 40 | +1,26 | +4,75 | −0,59 |
| Không ưu tiên | 257 / +0,11 | +0,0% | 207 | +3,87 | +4,67 | −0,06 |
| TOP | 26 / +5,05 | +19,4% | 19 | +3,28 | +2,36 | +0,22 |
| A/B | 70 / +13,74 | +19,6% | 41 | +2,21 | +4,86 | −0,44 |
| A | 11 / +2,22 | +20,2% | 8 | +0,29 | +1,43 | −0,43 |
| B | 59 / +11,52 | +19,5% | 33 | +1,92 | +3,43 | −0,28 |
| C+ | 30 / −3,58 | −11,9% | 30 | −3,58 | +3,17 | −1,32 |
| C | 219 / +2,06 | +0,9% | 176 | +6,49 | +1,39 | +0,41 |


| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| Chấp bàn FT | 71 / +7,40 | +10,4% | 53 | +6,14 | +5,10 | +0,15 |
| Tài/Xỉu bàn FT | 71 / +10,98 | +15,5% | 53 | +9,54 | +1,75 | +1,09 |
| Góc FT | 71 / −3,49 | −4,9% | 53 | −5,44 | +0,18 | −0,84 |
| Góc H1 | 71 / −6,67 | −9,4% | 53 | −9,12 | +0,79 | −1,48 |
| Chấp góc FT | 35 / +4,01 | +11,5% | 35 | +4,01 | +1,60 | +0,44 |


| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| A/B Chấp bàn FT | 27 / +4,44 | +16,4% | 15 | +2,84 | +2,36 | +0,13 |
| A/B Tài/Xỉu bàn FT | 17 / +3,70 | +21,8% | 10 | +0,59 | +1,07 | −0,16 |
| A/B Góc FT | 13 / −0,16 | −1,2% | 7 | −3,43 | +0,60 | −1,70 |
| A/B Góc H1 | 10 / +6,95 | +69,5% | 6 | +3,40 | +0,56 | +1,28 |
| A/B Chấp góc FT | 3 / −1,19 | −39,7% | 3 | −1,19 | +0,28 | −0,89 |


| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| Chấp bàn A/B | 27 / +4,44 | +16,4% | 15 | +2,84 | +2,36 | +0,13 |
| Chấp bàn C+ ½R | 5 / +0,43 | +17,1% | 5 | +0,43 | +0,30 | +0,11 |

C+ chấp bàn ở bảng trên giả định đồng loạt ½R theo yêu cầu, tổng vốn 2,5R cho 5 cửa. Bảng RR chính vẫn mặc định 1R.

### Lệch thị trường và các cờ

Độ lệch có dấu = xác suất ước tính suy từ EV/giá trừ xác suất bỏ biên **trong AV**. Chữ “Gộp” ở đầu AV thường là mẫu thô. Mốc AV làm tròn đến % nên cửa sát ranh có thể đổi nhóm nếu lấy số chính xác. Quy ước 4 điểm thuộc 4–8 và 8 điểm vẫn thuộc 4–8.

| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| <0 điểm | 7 / −3,05 | −43,5% | 7 | −3,05 | −0,26 | −1,08 |
| 0–4 điểm | 95 / +7,97 | +8,4% | 95 | +7,97 | −1,55 | +1,03 |
| 4–8 điểm | 48 / +2,77 | +5,8% | 48 | +2,77 | +2,88 | −0,02 |
| >8 điểm | 25 / −4,39 | −17,6% | 25 | −4,39 | +3,55 | −1,72 |
| Thiếu AV bỏ biên hoặc EV | 144 / +8,93 | +6,2% | 72 | +1,83 | +4,80 | −0,38 |

Cờ mục 27 và mục 28 chỉ xét 28–29/11, lấy cờ lưu trong AY/BL và bước chấm của hồ sơ khớp. Hai dòng có BK nhưng chưa xác nhận được cờ được ghi riêng. Dòng “trung tính” có xác nhận khi nguồn lưu cho phép. Mục 30(c) được tính riêng.

| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| Đội hình • Ủng hộ | 20 / +4,66 | +23,3% | 20 | +4,66 | +0,04 | +1,07 |
| Đội hình • Phản bác | 17 / −0,40 | −2,3% | 17 | −0,40 | +0,49 | −0,23 |
| Đội hình • Trung tính | 136 / −0,83 | −0,6% | 136 | −0,83 | +4,08 | −0,45 |
| Đội hình • Có BK, chưa rõ cờ | 2 / −0,14 | −7,0% | 2 | −0,14 | +0,01 | −0,11 |
| Đội hình • Thiếu cờ lưu | 0 / +0,00 | — | 0 | — | — | — |


| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| Mục 28 • Ủng hộ | 18 / −6,75 | −37,5% | 18 | −6,75 | +0,04 | −1,74 |
| Mục 28 • Phản bác | 10 / −3,30 | −33,0% | 10 | −3,30 | −0,06 | −1,08 |
| Mục 28 • Trung tính | 42 / −2,07 | −4,9% | 42 | −2,07 | +0,14 | −0,37 |
| Mục 30 • Phản bác | 5 / +4,48 | +89,6% | 5 | +4,48 | +0,31 | +1,99 |
| Mục 30 • Trung tính | 30 / −0,47 | −1,6% | 30 | −0,47 | +1,29 | −0,35 |

### Brier A/B 28–29/11

Cùng 22 kèo A/B có đủ thành phần, trong đó Brier nhị phân dùng 19 kèo thắng/thua đủ. Cột toàn mẫu dùng đích hiệu dụng `(1 + RR)/giá` tương thích với p suy từ EV, giữ cả hoàn và nửa. Kết quả thấp hơn tốt hơn. Mẫu A/B được chọn bằng chính các tín hiệu đang đo và rất nhỏ.

| Thành phần | Brier hiệu dụng (22) | Brier nhị phân (19) |
| --- | --- | --- |
| Mẫu thô | 0,1993 | 0,2240 |
| Mẫu đã co | 0,2079 | 0,2349 |
| Mô hình ở giá đã lưu | 0,2142 | 0,2402 |
| Thị trường bỏ biên | 0,2247 | 0,2538 |
| Gộp lúc chốt | 0,2131 | 0,2403 |

### Từng kèo thua của hợp A/B hoặc có nhãn Ưu tiên/TOP

Có 30 kèo ngoài thẻ, gồm cả các nhãn tier C cũ và kèo thua nửa. Cột cuối tóm tắt tín hiệu AU/AV/AY/BK và thực tế AZ. Thiếu diễn biến chi tiết thì chỉ nêu cửa bị phá ở mốc nào và tín hiệu có trước trận. Giá lấy đúng AT, EV hiển thị “—” khi AY thiếu EV.
#### Ngoài thẻ • 1/3

| Tab:dòng | Trận | Cửa | Giá | Tier/nhãn | EV | KQ | Dấu hiệu và thực tế |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CL:157 | Galatasaray – Aston Villa | Tài 9,5 góc FT | 1,9 | B/ƯT/TOP | — | Thua | Mẫu 7/10. AY báo thiếu mũi nhọn Gala, dù hai cánh dự kiến đá (AV). Chỉ 6 góc, Villa có 1. AY còn lưu giá vé 1,81. |
| CL:165 | Como – AEK Athens | Como -1,5 FT | 1,72 | C/ƯT | — | Thua | AY đã hạ C vì giá hết lợi thế nhưng còn nhãn cũ. Como chỉ thắng 1–0. |
| CL:171 | Feyenoord – Porto | Tài 3 bàn FT | 2,0 | C/ƯT | — | Thua | Mẫu 62% sau bỏ hoàn. AY ghi Porto sân khách đá chặt. FT chỉ 1 bàn. |
| CL:185 | Real Madrid – PSV Eindhoven | PSV Eindhoven +2,5 FT | 1,97 | B/ƯT/TOP | — | Thua | AV ghi cửa PSV tăng 1,80 → 1,97 và lấy ngưỡng Real thắng cách ≥3 từ 2/5. PSV dẫn 1–0 H1, thua 1–5 FT. |
| CL:186 | Real Madrid – PSV Eindhoven | Xỉu 4,5 bàn FT | 1,9 | C/ƯT | — | Thua | AY ghi mẫu 60% và hòa vốn 55,6%. H1 có 1 bàn, FT có 6. |
| CL:190 | Slovan Bratislava – Real Betis | Slovan Bratislava +1,5 FT | 2,1 | C/ƯT | — | Thua | AY ghi hai chiều phân tích trái nhau. Betis thắng 2–0, vượt mốc +1,5. |
| CL:196 | Sabah FK – Barcelona | Xỉu 4,5 bàn FT | 2,01 | B | — | Thua | AY đã nhận diện Barça đủ hàng công. Barça ghi 4, Sabah ghi 1. |
| CL:200 | Slavia Praha – Villarreal | Slavia Praha +0,5 FT | 1,65 | B/ƯT | — | Thua | AY ghi biên giá mỏng, nên tìm ≥1,70. FT Slavia 0–1 dù góc 13–0. |
| CL:210 | Club Brugge – Liverpool | Club Brugge +1 FT | 1,83 | B | — | Thua | Lập luận sân nhà và Liverpool vắng trụ cột trong AY không giữ được cửa. FT 0–3. |
| CL:215 | Inter – VfB Stuttgart | VfB Stuttgart +1,5 FT | 1,87 | B | — | Thua | Mẫu 70% theo AY. Inter ghi hai bàn sau H1 0–0, FT 2–0. |

#### Ngoài thẻ • 2/3

| Tab:dòng | Trận | Cửa | Giá | Tier/nhãn | EV | KQ | Dấu hiệu và thực tế |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CL:220 | Shakhtar Donetsk – Fenerbahçe | Shakhtar Donetsk 0 FT | 2,23 | C/ƯT | — | Thua | AY chỉ ghi biên mỏng, tier C. Kèo đồng banh thua với FT 0–1. |
| CL:221 | Shakhtar Donetsk – Fenerbahçe | Tài 2,5 bàn FT | 1,77 | B/ƯT | — | Thua | AY cảnh báo Shakhtar đá chặt dù mẫu 70%. FT 0–1. |
| EL:153 | Beşiktaş – Hapoel Beer Sheva | Xỉu 4,5 góc H1 | 1,69 | B/ƯT/TOP | +11,9% | Thua | Kỳ vọng 3,7 góc H1. Chốt chưa có đội hình Beşiktaş. H1 9 góc dù 0–0. |
| EL:157 | Celta Vigo – AFC Bournemouth | Xỉu 9,5 góc FT | 1,7 | B/ƯT | +6,9% | Thua | Kỳ vọng 8,5. FT 11 góc, AZ có đỏ Diakité nhưng thiếu thời điểm để quy nguyên nhân. |
| EL:162 | Dinamo Zagreb – Bayer Leverkusen | Xỉu 9,5 góc FT | 1,86 | B/ƯT | +8,5% | Thua | Kỳ vọng 8,9. H1 đã 10 góc với Leverkusen dẫn 2–0, FT 12. |
| EL:170 | Olympiacos – Milan | Olympiacos 0 FT | 2,08 | B/ƯT | +13,3% | Thua | AY ghi hai bên cùng vắng nhiều trụ cột. Olympiacos dẫn H1 rồi thua 2–4. |
| EL:190 | Crystal Palace – Real Sociedad | Real Sociedad +0,5 FT | 1,83 | B/ƯT | +24,8% | Thua | Chốt Mateta và Nketiah đá chính, giá cửa tăng 1,83 → 1,94. Sociedad có đỏ, FT 1–2. |
| EL:192 | Crystal Palace – Real Sociedad | Tài 9,5 góc FT | 1,86 | B/ƯT | +11,2% | Thua | AY lên B khi Mateta/Nketiah đá chính. Cửa thiếu 1 góc, AZ có đỏ Sociedad, chưa rõ tác động. |
| EL:200 | Hoffenheim – Sturm Graz | Sturm Graz +1,5 FT | 2,02 | B/ƯT | +33,0% | Thua | Chốt thiếu nhiều người và Hoffenheim nâng chấp −1,5 → −1,75. Sturm dẫn H1 rồi thua 1–3. |
| EL:201 | Hoffenheim – Sturm Graz | Xỉu 3,5 bàn FT | 1,87 | B/ƯT | +9,5% | Thua | Pinnacle nâng tổng 3,5 → 3,75. Vắng người tấn công của Sturm được dùng để giữ cửa Xỉu. FT 4 bàn. |

#### Ngoài thẻ • 3/3

| Tab:dòng | Trận | Cửa | Giá | Tier/nhãn | EV | KQ | Dấu hiệu và thực tế |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EL:205 | Juventus – Omonia Nicosia | Omonia Nicosia +2,25 FT | 1,83 | A/ƯT/TOP | +33,7% | Thua | Kỳ vọng Juve 1,74 bàn và AY ghi xoay tua. AV cảnh báo mẫu khác trình độ. Juve ghi 4, thắng cách 3. |
| EL:206 | Juventus – Omonia Nicosia | Xỉu 3,5 bàn FT | 1,87 | B/ƯT | +17,8% | Thua | Kỳ vọng 2,8 bàn, Pinnacle hạ mốc theo Xỉu. H1 đã 3 bàn, FT 5. |
| EL:232 | Sunderland – Jagiellonia Białystok | Xỉu 9,5 góc FT | 1,9 | B/ƯT | +11,0% | Thua | AY dẫn giá Xỉu bàn để hỗ trợ nhận định trận chặt. FT chỉ 2 bàn nhưng 11 góc, 8 của Sunderland. |
| PL:155 | Leeds United – Coventry City | Coventry +1,25 FT | 1,813 | A/ƯT/TOP | +10,9% | Thua | AV ghi cửa dưới chênh 181 Elo. BK không có tín hiệu phản bác đã chấm. Leeds dẫn 2–0 H1, thắng 3–0. |
| PL:207 | Fulham – AFC Bournemouth | AFC Bournemouth 0 góc FT | 2,1 | B/ƯT | +9,1% | Thua | AY ghi Bournemouth mệt và có nguy cơ xoay tua. Kỳ vọng Bournemouth nhỉnh góc nhưng FT góc 3–2 cho Fulham, AZ ghi có đỏ. |
| LL:166 | Elche – Atlético Madrid | Xỉu 2,75 bàn FT | 1,943 | B/ƯT/TOP | +8,6% | Thua | Kỳ vọng 2,5 bàn và ghi chú Atlético mệt. H1 đã 1–3, FT 2–3. |
| LL:181 | Deportivo A Coruña – Barcelona | Xỉu 3,75 bàn FT | 1,935 | B/ƯT/TOP | +7,5% | Thua | Kỳ vọng 3,3 bàn và ghi chú Barça mệt. Barça ghi 5, tổng 6 bàn. |
| LL:182 | Deportivo A Coruña – Barcelona | Xỉu 10 góc FT | 1,9 | B/ƯT/TOP | +6,3% | Thua | Kỳ vọng 9,1 góc và cờ trung tính. BL ghi Barça chuyển tạt thành góc 0,55. H1 8, FT 12. |
| BL:176 | VfB Stuttgart – Eintracht Frankfurt | Xỉu 3,75 bàn FT | 1,962 | B/ƯT | +6,6% | Thua nửa | Kỳ vọng 3,5 bàn. FT đúng 4 bàn, nửa Xỉu 4 hoàn và nửa Xỉu 3,5 thua. |
| BL:200 | Werder Bremen – Mönchengladbach | Gladbach +1,5 góc FT | 1,84 | A/ƯT/TOP | +12,3% | Thua | Kỳ vọng góc 4,9–5, cờ trung tính. BK không phản bác lúc chốt. Bremen thắng góc 7–4, chênh +3. |

#### Thẻ • nhãn lịch sử

| Tab:dòng | Trận | Cửa | Giá | Tier/nhãn | EV | KQ | Dấu hiệu và thực tế |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CL:164 | Arsenal – Borussia Dortmund | Tài 3,5 thẻ FT | 2,31 | B | — | Thua | AY dựa giá 2,31 và trọng tài, lưu khác biệt quy đổi. AZ ghi 0 thẻ. |
| CL:169 | Como – AEK Athens | Xỉu 3,5 thẻ FT | 1,53 | B/ƯT | — | Thua | AY ghi giá giảm 1,70 → 1,53 và trọng tài sát ngưỡng. AZ có 5 thẻ. |
| CL:179 | Manchester City – Napoli | Tài 3,5 thẻ FT | 2,13 | B | — | Thua | AY nâng nhờ mẫu 70% và trọng tài Kovács. AZ ghi 1 thẻ. |
| CL:184 | RB Leipzig – Lens | Xỉu 3,5 thẻ FT | 1,75 | C/ƯT | — | Thua | AY ghi trọng tài phản bác Xỉu và đã để C bỏ qua. AZ có 6 thẻ. |
| CL:199 | Sabah FK – Barcelona | Tài 3 thẻ FT | 1,92 | B/ƯT/TOP | — | Thua | AY dựa mẫu 76% bỏ hoàn và trọng tài trên trung bình. AZ có 1 thẻ. |
| CL:209 | Atlético Madrid – Viking | Tài 3,5 thẻ FT | 2,62 | A/ƯT | — | Thua | AY dựa mẫu 70% và trọng tài. AZ 1 vàng + 1 đỏ trực tiếp, quy đổi 3, dưới 3,5. |
| CL:214 | Club Brugge – Liverpool | Tài 3,5 thẻ FT | 1,88 | B/ƯT | — | Thua | AY dựa mức trọng tài trên 5,5 thẻ/trận. AZ ghi 0 thẻ. |

EV ở bảng lấy từ trường EV chuẩn trong AY. `EL:201` còn có ước tính chốt khoảng +8% ghi trong văn xuôi, bên cạnh trường +9,5%. `EL:190` và `EL:200` ghi EV trước phần hạ từ A xuống B và không lưu EV mới. Dùng +8% cho riêng EL:201 chỉ đổi ΣEV 0,015R. Các trường hợp này không nên hiểu là có xác suất chốt đủ độ chính xác để chấm lại tier.

## 3. Bài học và việc cần duyệt

### Bài học sau trận có nguyên nhân và hồ sơ áp dụng

- **Giá đi ngược lúc chốt, mục 14(1).** `EL:190` tăng giá do tin đội hình và `EL:200` xấu đi ¼ bàn, 2 kèo −2,00R, ROI −100%, z −2,01. `EL:201` cũng ghi mốc tổng dịch ngược, cả ba ca −3,00R, ROI −100%, z −2,33. Đây là vấn đề về tín hiệu lúc chốt có ghi nhận, không chứng minh mỗi kèo thua vì biến động giá. Hai ca chấp đã được ghi vào A1 và bộ chấm mục 14(1). Khi đủ điều kiện, `rules/engine.py:grade` hạ C và `rank` loại khỏi Ưu tiên/TOP. Ca kiểm mục 14(1) đã có trong `rules/kiem_thu.py`. Ba ca lịch sử giữ nguyên. Không suy số TOP thay thế từ ba cửa đã thua.
- **Nhóm thẻ lệch Elo, mục 29.** Sau ghép hồ sơ lịch sử: 17 kèo −8,46R, ROI −49,8%. Chỉ 10 kèo có EV trên Sheet để tính z của mẫu con, xem dòng dưới. `CL:199` Tài 3 chỉ 1 thẻ và `CL:209` Tài 3,5 chỉ 3 thẻ. Mục 29(d) đã chặn ưu tiên trận quá lệch, mục 5 đã siết điều kiện lên B. Chưa có căn cứ điều chỉnh ranh 100/200.
- **Một trận có thể làm thua nhiều cửa.** `EL:200/201` và `EL:205/206` đều có cửa dưới và Xỉu, tổng 4 kèo −4R, ROI −100%, z theo công thức A1 −2,74. A1 14(3) đã ghi tương quan và để **CHỜ DUYỆT**. Không dùng bốn kèo trong hai trận như bốn quan sát độc lập. Chưa có dữ liệu để xác lập điều kiện loại cửa hay cửa thay thế trước trận.

| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| Thẻ quá lệch • ghép hồ sơ | 17 / −8,46 | −49,8% | 10 | −3,21 | +0,21 | −1,17 |
| EL Xỉu góc FT A/B | 4 / −2,25 | −56,2% | 4 | −2,25 | +0,34 | −1,46 |
| EL 27/11 • toàn A/B | 19 / −4,30 | −22,6% | 19 | −4,30 | +2,92 | −1,85 |

### Kiểm quy tắc đã áp dụng và các nhóm cần theo dõi

- **Mục 8 và 9, duyệt 10:40 ngày 28/11.** Lịch sử `ffd0454` ghi chặn lệch >8 điểm, yêu cầu C+ có mẫu ≥8, thêm nhãn tier cũ và ưu tiên góc khi EV kém ≤2 điểm cùng tier. Trần thực hiện ở `rules/engine.py:grade`, công thức ở `model.py:evaluate` và `chc_eval`, thứ tự ở `rules/engine.py:rank`. Đã có ca kiểm trong `rules/kiem_thu.py`. Không thể quy riêng số kèo đổi Ưu tiên/TOP cho từng chỉnh sửa vì thiếu đầy đủ ảnh chốt đối chứng ngay trước và sau trên cùng tập kèo.
- **Đối chiếu trần >8 điểm.** Trong 9 tệp `engine_*.json` có 367 bản ghi có giá để xác minh 40/30/30, 0 lệch EV >0,001. Toàn bộ đều có giá hai cửa. Xét riêng trần, 310 lượt bản ghi sau giờ áp, 15 lượt ngoài thẻ trước giờ áp, 0 lỗi trong phạm vi hồ sơ. Có 43 lượt bị chặn, 31 mã dòng duy nhất trong engine vì bản ghi có thể lặp giữa các lượt. Sheet có 31 dòng đã chấm ghi rõ bị chặn, 26 dừng ở C+, 5 về C qua các bước kế tiếp, 0 còn Ưu tiên/TOP. Đối chiếu ví dụ `PL:157` 9,3 điểm, `PL:158` 10,6, `LL:172` 15,2, `BL:203` 12,3, `PL:260` 8,1. `BL:200` A và TOP, lệch khoảng 9,0 điểm, thuộc khung 02:30 trước 10:40.

| Nhóm | n / RR | ROI | n có EV | RR của mẫu EV | ΣEV | z |
| --- | --- | --- | --- | --- | --- | --- |
| Bị chặn 28–29/11 và 02–04/12 | 31 / +3,62 | +11,7% | 31 | +3,62 | +4,51 | −0,17 |
| Bị chặn trong tuần | 22 / −2,40 | −10,9% | 22 | −2,40 | +3,18 | −1,30 |
| Bị chặn 02–04/12 | 9 / +6,01 | +66,8% | 9 | +6,01 | +1,33 | +1,68 |
| A/B giữ lại, lệch ≤8 | 34 / +5,23 | +15,4% | 34 | +5,23 | +2,83 | +0,42 |
| A/B sát trần, >6 đến 8 | 15 / +0,06 | +0,4% | 15 | +0,06 | +1,41 | −0,36 |

- **Lối đá mục 28.** Cờ ủng hộ −6,75R/18, ROI −37,5%, z −1,74. Cờ phản bác mục 30(c) +4,48R/5, ROI +89,6%, z +1,99. Đây là hai nhóm nhỏ và gồm nhiều cửa trên cùng trận. `EL:157/162/232` minh họa Xỉu góc vỡ mốc trước khi áp hệ cờ mới. `LL:182` là ca Xỉu bị vượt mốc dù cờ trung tính. Không đủ diễn biến để quy kết hiệu quả của từng cờ. **CHỜ DUYỆT** kết luận theo dõi, giữ tiêu chí hiện hành.
- **Đội hình mục 27 và chấp bàn.** Cờ ủng hộ 20 kèo +4,66R, ROI +23,3%, z +1,07. Chấp bàn A/B 27 kèo +4,44R, ROI +16,4%, z +0,13 trên 15 EV. Giữ cách dùng tin lực lượng/Agent Reach làm điểm cộng theo 14(8c) và 27(e). Không thấy nhật ký Agent Reach riêng để định lượng tác động của nguồn này.
- **RR âm theo nhóm.** Góc FT/H1 âm ở tổng, còn H1 A/B dương +6,95R/10. Ngày 27/11, Ưu tiên A/B −5,25R/18, thấp hơn cả ngày +1,83R/72. Ngày 29/11, Ưu tiên vẫn +1,08R/12 trong ngày tổng âm. Hồ sơ cấp không có đủ tuần 16–22/11 để xác nhận âm hai tuần liên tiếp.
- **Kết luận 0(k).** Các nguyên nhân rõ ở trên đã có quy tắc xử lý hoặc đã được ghi chờ duyệt. Mẫu mở rộng cho thấy nhóm bị giới hạn >8 có RR đổi chiều giữa hai giai đoạn. Chưa có bài học mới đủ điều kiện 0(k)(1), cũng chưa có đề xuất đổi câu A1, hàm, ngưỡng hay trọng số theo 0(k)(2). Các thử nghiệm ở phần 4 là đối chứng định lượng, không phải đề xuất cài đặt. Do vậy không phát sinh bản sửa A1 hoặc patch. Mã ca kiểm độc lập ở phần 4 chỉ kiểm công thức hiện hành.

## 4. Backtest các mục rà soát 28/11

### (6) So 40/30/30, 30/20/50 và 20/20/60

Giữ nguyên từng cửa và giá AT. Mẫu co = (mẫu thô + thị trường)/2, mô hình suy từ EV mô hình ở đúng giá. Dùng thị trường bỏ biên từ hai giá khớp hoặc xác suất lưu. Nhóm EV ≥5% xét theo EV tính lại của chính phương án, trước lọc tier và trước xếp Ưu tiên/TOP. Brier tính trên tập chung có đủ đầu vào. Số trong ngoặc ở cột n cho biết kèo được thêm và bị loại khỏi nhóm EV ≥5% so với 40/30/30.
#### 25/11–04/12 • 312/384 kèo đủ đầu vào

| Trọng số | Brier hiệu dụng | Brier nhị phân | n / RR (thêm, bỏ) | ROI | z |
| --- | --- | --- | --- | --- | --- |
| 40/30/30 | 0,2264 | 0,2457 | 104 / +7,53 (+0, −0) | +7,2% | −0,43 |
| 30/20/50 | 0,2259 | 0,2454 | 60 / +13,02 (+0, −44) | +21,7% | +0,99 |
| 20/20/60 | 0,2258 | 0,2453 | 32 / +5,12 (+0, −72) | +16,0% | +0,46 |

#### 25–29/11 • 247/319 kèo đủ đầu vào

| Trọng số | Brier hiệu dụng | Brier nhị phân | n / RR (thêm, bỏ) | ROI | z |
| --- | --- | --- | --- | --- | --- |
| 40/30/30 | 0,2308 | 0,2482 | 81 / +2,69 (+0, −0) | +3,3% | −0,78 |
| 30/20/50 | 0,2297 | 0,2471 | 48 / +4,94 (+0, −33) | +10,3% | +0,05 |
| 20/20/60 | 0,2291 | 0,2465 | 24 / −0,24 (+0, −57) | −1,0% | −0,50 |

#### 02–04/12 • 60/60 kèo đủ đầu vào

| Trọng số | Brier hiệu dụng | Brier nhị phân | n / RR (thêm, bỏ) | ROI | z |
| --- | --- | --- | --- | --- | --- |
| 40/30/30 | 0,2114 | 0,2374 | 23 / +4,84 (+0, −0) | +21,1% | +0,53 |
| 30/20/50 | 0,2132 | 0,2396 | 12 / +8,08 (+0, −11) | +67,3% | +2,11 |
| 20/20/60 | 0,2151 | 0,2419 | 8 / +5,36 (+0, −15) | +67,0% | +1,77 |

Còn thiếu 72 kèo C1 vì dữ liệu chốt không đủ bộ xác suất để trộn trên cùng cửa. Có 19 dòng dùng số tròn từ Sheet, gồm EL:190 và EL:200. Nhóm sát 5% có thể đổi nếu có số thô. Ngày 01/12 có 5 kèo đủ đầu vào và không cửa nào đạt 5% ở cả ba phương án. 30/20/50 cho RR nhóm chọn cao nhất cả giai đoạn, trong khi 20/20/60 có Brier thấp nhất toàn kỳ và 40/30/30 đứng đầu Brier ngày 02–04/12. Chênh Brier toàn kỳ dưới 0,0006. Nhóm EV ≥5% ngày 02–04/12 chỉ có 8–23 kèo. Chưa đủ để chọn trọng số mới.

#### Đối chiếu trên hồ sơ repo
Nối từng cửa trong `ket_qua_*.json` với `engine_*.json` khi mốc, cửa, giá và kết quả khớp. Repo có **105** cửa ngoài thẻ đã chấm và **99** đủ bộ xác suất. Trong đó 94 cửa đủ trong tuần, 5 ngày 01/12, 0 ngày 02–04/12 vì repo thiếu `ket_qua_02-12.json`, `ket_qua_03-12.json`, `ket_qua_04-12.json`. Phần mở rộng 02–04/12 dùng BA từ Sheet. Hai nguồn có nhiều cửa trùng nên không cộng mẫu. 6 cửa `ket_qua_sang_28-11.json` có EV lúc chốt nhưng thiếu engine cùng EV để phục hồi bộ thành phần.

| Trọng số | Brier hiệu dụng | Brier nhị phân | n / RR (thêm, bỏ) | ROI | z |
| --- | --- | --- | --- | --- | --- |
| 40/30/30 | 0,2337 | 0,2531 | 30 / −1,37 (+0, −0) | −4,6% | −0,92 |
| 30/20/50 | 0,2321 | 0,2515 | 19 / +0,36 (+0, −11) | +1,9% | −0,32 |
| 20/20/60 | 0,2311 | 0,2505 | 8 / −2,94 (+0, −22) | −36,8% | −1,30 |

### (8) Điều chỉnh mẫu theo Elo đối thủ

Chưa đủ để chạy đối chứng Elo từng trận. `results/phong_do_*.json` có 640 dòng trận mẫu (lượt theo đội mục tiêu) của 32 trận sắp đá, đã lưu đối thủ và ngày nhưng thiếu Elo theo ngày của từng đối thủ. Các bản ghi H/A cũ trong engine thường bỏ tên và ngày. `elo/elo_all.json` là ảnh ClubElo theo lần cập nhật, không có chuỗi lịch sử. `khuon/nap.py:elo_club` khớp tên để lấy Elo trong ảnh đó. J1 còn dùng Elo ước tính từ BXH cho cặp đang phân tích. Cần ID đội/đối thủ của 10 trận mỗi bên, ngày chính xác và Elo hai đội trước từng trận (hoặc BXH lịch sử đồng thang cho J1/ACL) để thử mà không đưa thông tin về sau vào mẫu.

### (9) Mẫu 10 trận giảm dần

Thử (0,9^i) với trận mới nhất (i=0). Mỗi đội giữ 10 trận của đúng cửa và mốc. Giữ quy tắc `model.rate` bỏ hoàn, thắng nửa góp 0,5, thua nửa góp 0 vào tử. Chỉ nhận chuỗi tái dựng khớp tỷ lệ mẫu lưu trong sai số hiển thị. Dùng H/A của engine hoặc bảng phong độ có ngày. Giữ nguyên mô hình và thị trường, chỉ đổi phần mẫu của công thức 40/30/30. Đây là phép thử phần mẫu, không đổi trọng số mô hình tách sân ở mục 20 hoặc kiểm tra 5 trận ở 14(8b).

| Giai đoạn | Cách tính | Brier hiệu dụng | Brier nhị phân | n EV ≥5% / RR | ROI | z |
| --- | --- | --- | --- | --- | --- | --- |
| 25/11–04/12 (237) | Đều | 0,2245 | 0,2452 | 77 / +4,46 | +5,8% | −0,46 |
| 25/11–04/12 (237) | Giảm dần | 0,2242 | 0,2448 | 80 / +4,92 | +6,1% | −0,43 |
| Tuần (172) | Đều | 0,2302 | 0,2486 | 54 / −0,38 | −0,7% | −0,90 |
| Tuần (172) | Giảm dần | 0,2299 | 0,2483 | 57 / −0,42 | −0,7% | −0,91 |
| 02–04/12 (60) | Đều | 0,2114 | 0,2374 | 23 / +4,84 | +21,1% | +0,53 |
| 02–04/12 (60) | Giảm dần | 0,2106 | 0,2363 | 23 / +5,34 | +23,2% | +0,63 |

Giảm dần cải thiện Brier nhẹ, RR nhóm chọn trong tuần giảm khoảng 0,04R và tăng 0,50R ở đoạn 02–04/12. Chênh lệch nhỏ và chưa đủ để thay mẫu đều.

### (4) Ca kiểm trọng số

`out/ca_kiem_trong_so.py` có hai ca độc lập, dùng mẫu dựng sẵn theo phong cách `rules/kiem_thu.py`. Hai ca đều đạt. Kiểm công thức, mẫu co, giá bất đối xứng, mốc ¼ để phân biệt xác suất ở giá 2 với ở giá thực, và nhánh thiếu cửa đối diện 55/45. Mục 8(b) hiện ghi nguyên văn: “Xác suất ước tính = 40% mô hình + 30% mẫu đã co + 30% công bằng (thiếu giá cửa kia: 55% mô hình + 45% mẫu); EV% = xác suất ước tính × odds − 1.” Repo đã có ca `_w8`. Bản độc lập bổ sung H1 và kiểm nhánh thiếu một giá ở cả `evaluate` và `chc_eval`.

Tái lập từ `/tmp/tuan`:

```bash
python3 -B out/tinh_rr.py
python3 -B out/tao_bao_cao.py
python3 -B out/ca_kiem_trong_so.py
```

`so_lieu.json` lưu số chưa làm tròn, số kèo có EV, ΣEV, chênh lệch, SD, z, mã dòng theo nhóm, và nguồn xác suất. Báo cáo chỉ dùng khóa tuần đã cung cấp làm mốc so. Phần sau là nội dung đề xuất bổ sung vào bản 7 phần, ưu tiên các dòng có thay đổi hoặc cần ghi rõ nguồn/phạm vi.

## BẢN TÓM TẮT 7 PHẦN ĐỀ XUẤT GHI

### 1. RR chính trừ thẻ

• Bổ sung phạm vi “Ưu tiên A/B” = có nhãn Ưu tiên 1/2 và tier A/B, 8 nhãn tier C lịch sử nằm trong nhóm ngoài Ưu tiên A/B.

### 2. Theo ngày

• Bổ sung 27/11, Ưu tiên A/B ROI −29,2% so với tổng +2,5% và ngoài Ưu tiên +13,1%. Đợt này đã rà từng cửa thua.

### 3. Theo loại kèo A/B + Chấp góc FT

• Bổ sung chấp bàn A/B 27 kèo +4,44R, ROI +16,4%, z +0,13 trên 15 EV. Chấp góc FT A/B chỉ 3 kèo, mẫu nhỏ.

### 4. Kèo thẻ riêng

• Bổ sung nguồn phân loại cho 36 thẻ C1/EL. Khi thiếu BL/AV, dùng hồ sơ Elo lịch sử `rr_tuan_23-29_tach_the.json`.
• Bổ sung chú thích hai dòng LL:159 và LL:164 bỏ khỏi tuần vì thiếu giá và chưa chấm.

### 5. Nguyên nhân chính

• `EL:190/200/201` có tín hiệu giá/mốc chốt đi ngược được ghi trước trận, 3 kèo −3,00R, z −2,33. `EL:200/201` và `EL:205/206` tạo hai cụm rủi ro cùng trận.
• Đội hình ủng hộ +4,66R/20, z +1,07. Cờ lối đá ủng hộ mục 28 −6,75R/18, z −1,74. Các nhóm còn nhỏ.

### 6. Bài học đã cập nhật

• Làm rõ mục 8 thử +6,36R/20 so cách cũ +4,84R/33 trên 160/175 dòng có nhãn cũ. Nếu lấy mọi A/B theo AW thì +6,51R/22. Chặn lệch >8 điểm đã duyệt từ 28/11, 31 dòng chấm có dấu chặn trong phạm vi 28–29/11 và 02–04/12, không còn Ưu tiên/TOP. Không có bài học mới đã cập nhật trong lần rà này.

### 7. Review CHỜ DUYỆT

• Tiếp tục đối chiếu cờ góc mục 28 và tương quan mục 14(3) trên các lượt sau. Giữ ngưỡng/trọng số hiện hành trong khi chờ đủ mẫu. 30/20/50 đạt +13,02R/60 cửa EV ≥5% toàn giai đoạn, z +0,99, nhưng Brier 02–04/12 kém hơn 40/30/30. Với mẫu giảm dần, chênh Brier toàn kỳ khoảng 0,0004. Elo theo từng ngày của đối thủ mẫu còn thiếu.
