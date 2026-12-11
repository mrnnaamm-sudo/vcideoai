# Biên bản phân tích lại ngày 12/12/2026

- **A1 `59f07fc7a40d`** đối chiếu với `origin/main` (PR 83–86) và metadata sáu tab. **249/249 ca kiểm đạt.** C33 đạt với bốn gói Anti, đủ 14 trận.
- **Cổng ĐẠT 0 lỗi** · 14 trận, 81 kèo (9 B, 11 C+, 61 C) · 9.782 ô dữ liệu và **3 ghi chú C1** mục 9(g) ở LL, BL, PL. Ba ghi chú có đủ sáu thay đổi và giữ lịch sử cũ. Kế hoạch lưu tại `ke_hoach_ghi_12-12_lai.json`. Chưa ghi Google Sheet.
- Đối chiếu 81 khóa trận/thị trường với `engine_12-12_truoc.json` và hồ sơ Sheet lần trước. Lượt này là phân tích trước trận. Kiểm tra giá và XI chính thức theo mục 26(e) thực hiện ở lượt chốt T−20.

## Ưu tiên từng trận

Giờ Việt Nam. Tất cả kèo có nhãn trong hai bảng dưới đây đều tier B. EV làm tròn đến 0,1 điểm phần trăm.

| Giờ | Tab | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|---|
| 02:30 | BL | Hamburger SV – Schalke 04 | Hamburger SV −0,25 bàn FT @1,98 (+5,2%) | — |
| 03:00 | LL | Elche – Sevilla | Không vào | — |
| 12:00 | J1 | Cerezo Osaka – Machida Zelvia | Không vào | — |
| 12:00 | J1 | Shimizu S-Pulse – Vissel Kobe | Không vào | — |
| 14:00 | J1 | Gamba Osaka – Tokyo Verdy | Không vào | — |
| 20:00 | LL | Levante – Deportivo Alavés | Tài 2,5 bàn FT @1,99 (+7,1%) | — |
| 21:30 | BL | 1. FC Köln – RB Leipzig | Không vào | — |
| 21:30 | BL | Borussia Dortmund – Augsburg | Không vào | — |
| 21:30 | BL | Paderborn – Elversberg | Không vào | — |
| 21:30 | BL | VfB Stuttgart – Union Berlin | Xỉu 3,5 bàn FT @1,917 (+6,8%) | — |
| 22:00 | PL | Fulham – Brentford | Không vào | — |
| 22:00 | PL | Ipswich Town – Newcastle United | Newcastle United −0,5 góc FT @1,82 (+8,8%) | — |
| 22:00 | PL | Liverpool – Leeds United | Leeds United +0,5 bàn FT @2,03 (+5,3%) | — |
| 22:15 | LL | Villarreal – Rayo Vallecano | Rayo Vallecano +0,75 bàn FT @2,10 (+13,0%) | Rayo Vallecano +2 góc FT @1,909 (+8,4%) |

## TOP từng khung giờ

| Giờ VN | TOP 1 | TOP 2 |
|---|---|---|
| 02:30 | Hamburger SV −0,25 bàn FT @1,98 vs Schalke 04 | — |
| 03:00 | — | — |
| 12:00 | — | — |
| 14:00 | — | — |
| 20:00 | Levante – Alavés, Tài 2,5 bàn FT @1,99 | — |
| 21:30 | Stuttgart – Union Berlin, Xỉu 3,5 bàn FT @1,917 | — |
| 22:00 | Newcastle United −0,5 góc FT @1,82 vs Ipswich | Leeds United +0,5 bàn FT @2,03 vs Liverpool |
| 22:15 | Rayo Vallecano +0,75 bàn FT @2,10 vs Villarreal | Rayo Vallecano +2 góc FT @1,909 vs Villarreal |

## Thay đổi so với lần trước

| Trận | Cửa | Tier cũ → mới | Nhãn cũ → mới | Lý do theo A1 |
|---|---|---|---|---|
| Hamburger SV – Schalke 04 | Xỉu 9,5 góc FT | C+ → C | — | Mục 8(b) co kỳ vọng và tăng trọng số thị trường. EV +4,8% → +0,5%, dưới ngưỡng C+. |
| Levante – Alavés | Xỉu 9,5 góc FT | B → C | Ưu tiên 1 / TOP 1 → bỏ | Mục 8(b), EV +8,6% → +1,4%, dưới ngưỡng C+. Cờ lối đá ủng hộ chỉ ghi nhận theo mục 28(e). |
| Levante – Alavés | Tài 2,5 bàn FT | B → B | Ưu tiên 2 / TOP 2 → Ưu tiên 1 / TOP 1 | Mục 9 xếp lại sau khi kèo Xỉu góc FT xuống C. EV vẫn +7,1%. |
| Köln – Leipzig | Xỉu 10 góc FT | C+ → C | — | Mục 8(b), EV +2,2% → −0,5%, dưới ngưỡng C+. |
| Ipswich – Newcastle | Xỉu 10 góc FT | C+ → C | — | Mục 8(b), EV +11,9% → +1,5%, dưới ngưỡng C+. |
| Liverpool – Leeds | Tài 4 thẻ FT | C → C+ | — | Mục 5 T1 đạt với giá 1,935, xác suất mô hình cao hơn giá công bằng 13,0 điểm và trọng tài 43 trận, lệch +0,83 vàng/trận cùng cửa. Tier C+ ½R mô phỏng, RR riêng theo mục 29 và khóa nhãn theo T3. |

Ở Villarreal – Rayo, Tài 5 góc H1 và Rayo +2 góc FT đều tier B. EV lần lượt +5,6% và +8,4%, chênh 2,8 điểm nên thứ tự Ưu tiên giữ nguyên theo mục 9.

## Kèo chờ giá

| Tab | Trận | Thị trường |
|---|---|---|
| J1 | Gamba Osaka – Tokyo Verdy | Tài/Xỉu góc FT, Tài/Xỉu góc H1, chấp góc FT |
| LL | Levante – Alavés | Tài/Xỉu thẻ FT |
| LL | Villarreal – Rayo | Tài/Xỉu thẻ FT |

Cả năm dòng chờ giá đều tier C theo mục 6 và 8. Trọng tài của hai trận LL trên cũng chưa công bố trong hồ sơ.

## Ghi chú C1 ngày 12/12

So với `/tmp/p12/ke_hoach_lai_v1.json`, 0/9.782 ô giá trị khác nhau. Có 3 ghi chú C1 đổi phần ngày 12/12, gồm sáu dòng có EV mới. Lịch sử ghi chú khớp nguyên văn.

**La Liga**

```text
Thay đổi tier/Ưu tiên/TOP ngày 12/12/2026 (mục 9g):
• Levante – Deportivo Alavés: Tài 2,5 bàn FT – giữ tier B; Ưu tiên 2 • ★ TOP 2 khung 20:00 → Ưu tiên 1 • ★ TOP 1 khung 20:00 (EV +7,1%)
• Levante – Deportivo Alavés: Xỉu 9,5 góc FT – tier B → C; Ưu tiên 1 • ★ TOP 1 khung 20:00 → bỏ nhãn (EV +1,4%; EV dưới 2% sau khi co mẫu về thị trường)
```

**Bundesliga**

```text
Thay đổi tier/Ưu tiên/TOP ngày 12/12/2026 (mục 9g):
• Hamburger SV – Schalke 04: Xỉu 9,5 góc FT – tier C+ → C (EV +0,5%; EV dưới 2% sau khi co mẫu về thị trường)
• 1. FC Köln – RB Leipzig: Xỉu 10 góc FT – tier C+ → C (EV -0,5%; EV dưới 2% sau khi co mẫu về thị trường)
```

**Ngoại hạng Anh**

```text
Thay đổi tier/Ưu tiên/TOP ngày 12/12/2026 (mục 9g):
• Ipswich Town – Newcastle United: Xỉu 10 góc FT – tier C+ → C (EV +1,5%; EV dưới 2% sau khi co mẫu về thị trường)
• Liverpool – Leeds United: Tài 4 thẻ FT – tier C → C+ (EV +5,7%; kèo thẻ RR riêng (mục 29))
```

Dòng Tài 2,5 bàn Levante – Alavés chỉ ghi EV, chưa nêu lý do đổi hạng Ưu tiên/TOP. Dòng Tài 4 thẻ Liverpool – Leeds nêu RR riêng, chưa ghi điều kiện T1 giúp kèo lên C+.

## Đề xuất cho 01

- Rà soát chênh số thẻ giữa Anti và bộ máy theo mục 12. Trong 280 dòng phong độ ghép theo ID, tỷ số FT, tổng góc FT/H1 và 268 cặp xG có số ở cả hai bên đều khớp. Tổng vàng lệch ở 52 dòng và tổng đỏ ở 19 dòng. Trong 125 trận H2H ghép theo ID, phần có số ở cả hai bên lệch tổng thẻ ở 7 trận và tổng góc FT ở 1 trận (Levante – Alavés, ID `4187704`, Anti 11, bộ máy 9). Tên và số liệu 12 tháng của 9 trọng tài có mẫu ở cả hai bên đều khớp. Kết quả lượt này dùng số bộ máy tự nạp theo mục 33(d).
