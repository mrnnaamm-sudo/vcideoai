"""Dựng báo cáo từ so_lieu.json. Chạy sau tinh_rr.py."""
from tinh_rr import OUT, MARKETS, daystr, read

DATA = read(OUT / 'so_lieu.json')
R = DATA['rows']
MK = {**MARKETS, 'card': 'Thẻ FT'}
REF = DATA['comparisons']
lines = []


def add(s=''):
    lines.extend(s.strip().splitlines() if s else [''])


def table(head, rows):
    add()
    add('| ' + ' | '.join(head) + ' |')
    add('| ' + ' | '.join(['---'] * len(head)) + ' |')
    for row in rows:
        add('| ' + ' | '.join(str(v).replace('|', '∣') for v in row) + ' |')
    add()


def f(v, digits=2):
    return '—' if v is None else f'{v:+.{digits}f}'.replace('-', '−').replace('.', ',')


def pct(v):
    return '—' if v is None else f(100*v, 1) + '%'


def dec(v):
    return '—' if v is None else f'{v:.4f}'.replace('.', ',')


def pair(v):
    return f"{v['n']} / {f(v['rr'])}"


def comp(v):
    return (f"{v['n_cu']} / {f(v['rr_cu'])}", f"{v['n_moi']} / {f(v['rr_moi'])}", v['status'])


def check_table(src, label=lambda s:s):
    table(['Nhóm','Bản khóa n / RR','Tính lại n / RR','Đối chiếu'],
          [(label(k),*comp(v)) for k,v in REF[src].items()])


def z_table(groups, label=lambda s:s):
    table(['Nhóm','n / RR','ROI','n có EV','RR của mẫu EV','ΣEV','z'],
          [(label(k),pair(v),pct(v['roi']),v['n_ev'],f(v['rr_ev']) if v['n_ev'] else '—',f(v['ev']),f(v['z'])) for k,v in groups.items()])


def weights_rows(scenarios):
    return [(w,dec(v['soft']['score']),dec(v['binary']['score']),pair(v['ev5']),pct(v['ev5']['roi']),f(v['ev5']['z']))
            for w,v in scenarios.items()]


def compact(v):
    return f"{v['n']} kèo, {f(v['rr'])}R, ROI {pct(v['roi'])}, z {f(v['z'])}"


add('''
# Rà soát RR tuần 23–29/11/2026

**RR chung +12,23R / 319 kèo, ROI +3,8%. Ưu tiên A/B +12,12R / 62 kèo, ROI +19,5%. Thẻ −5,94R / 59 kèo. Chấp góc FT +4,01R / 35 kèo.** Các tổng số khớp khóa tuần. Ba nhóm Elo của thẻ cần nguồn lịch sử để tái lập.

## 1. Tính lại và đối chiếu

Dùng 6 bản chụp Sheet đọc lúc khoảng 10:10 giờ VN ngày 04/12. Dùng giá AT và kết quả BA, 1R/kèo kể cả ở tier C+. Tính kèo nửa theo nửa phần lãi/lỗ. Phân loại theo nhãn thị trường BE và nhận diện mục 30 ở khối riêng của các tab triển khai. CL và EL còn chứa kèo cũ ở dòng 200–239. Nhãn BE giữ đúng thị trường của các dòng này. Chấp góc J1 ở dòng thứ năm mỗi trận.

Bản sao đang ở `a8ddc96`. Quy chuẩn và siêu dữ liệu được đọc từ commit `3c8da27` mà không đổi checkout. SHA-256 rút gọn và mã ở sáu mục siêu dữ liệu cùng là `84d00da6f076`. Dữ liệu được cấp xác nhận đã so toàn văn 6 tab. Bộ đầu vào cục bộ chỉ có vùng kèo nên lần này kiểm được mã lưu, chưa thể tự so từng ký tự ghi chú A1. Bộ kiểm ý nghĩa chạy lại đạt 97 ca. Các tệp mô hình, engine và ca kiểm giống nhau ở hai commit.

### RR chính trừ thẻ
''')
check_table('chinh')
add('''
**KHỚP** 169T*–138B*–12H và ROI +3,8%. T* gồm thắng đủ và thắng nửa. B* gồm thua đủ và thua nửa. Ưu tiên dùng hai điều kiện đồng thời, tier A/B và nhãn Ưu tiên 1/2. Có 8 dòng tier C vẫn mang nhãn Ưu tiên cũ, tổng −2,49R. Chúng thuộc cột “Không ưu tiên” theo định nghĩa khóa tuần. TOP đọc từ nhãn chốt đầu AY.

### Theo ngày
''')
table(['Ngày','Tổng cũ → tính lại','Đối chiếu','ƯT A/B cũ → tính lại','Đối chiếu','ROI tổng / ƯT / ngoài ƯT'],[
    (daystr(int(k)), ' → '.join(comp(v)[:2]),v['status'],' → '.join(comp(REF['uu_tien_ngay'][k])[:2]),
     REF['uu_tien_ngay'][k]['status'],' / '.join(pct(DATA[n][k]['roi']) for n in ('days','pri_days','nonpri_days')))
    for k,v in REF['ngay'].items()])
add('''
### Theo giải
''')
check_table('giai',lambda s:'C1 (CL)' if s=='CL' else s)
add('''
### Theo thị trường
''')
table(['Thị trường','Toàn bộ cũ → tính lại','Đối chiếu','A/B cũ → tính lại','Đối chiếu'],
      [(MK[k],' → '.join(comp(v)[:2]),v['status'],' → '.join(comp(REF['AB_thi_truong'][k])[:2]),
        REF['AB_thi_truong'][k]['status']) for k,v in REF['thi_truong'].items()])
add('''
### Thẻ và kèo bỏ
''')
table(['Nhóm','Bản khóa n / RR','Chỉ BL/AV n / RR','Đối chiếu','Bổ sung nguồn lịch sử n / RR'],
      [(k,*comp(v),(' / '.join(comp(REF['the_Elo_bo_sung'][k])[1:]) if k in REF['the_Elo_bo_sung'] else '—')) for k,v in REF['the'].items()])
add(f'''
36 dòng C1/EL ({pair(DATA['cards']['Thiếu Elo'])}R) thiếu phân loại BL hoặc cặp Elo dùng được ở AV của chính dòng thẻ. Bổ sung bằng hồ sơ tuần `results/rr_tuan_23-29_tach_the.json` (đối chiếu giải, thứ tự, ngày, giá và RR theo kết quả). Phân bổ bổ sung là 11 cân bằng, 12 chênh vừa, 13 quá lệch. Ba số bản tuần **KHỚP** sau bổ sung. PL riêng 10 kèo +2,49R. Hồ sơ C1/EL có 7 kèo mà cả hai đội ≥1.800 Elo, −1,80R. Không có phân loại trận lớn đầy đủ theo cả derby và trận quyết định. Nhãn riêng “Thẻ ưu tiên” ghi ở AY có 0 kèo. Nhãn Ưu tiên/TOP cũ trên dòng thẻ nằm ngoài RR chính.

- Trong tuần bỏ `LL:159` Betis–Rayo và `LL:164` Málaga–Athletic, cả hai thiếu giá và chưa chấm. Mở rộng đến 04/12 bỏ thêm `PL:259` Chelsea–Palace, Xỉu 5,5 thẻ, vì giá và BA trống trong bản đọc. Tệp sao lưu trước ghi có cửa Tài 4,5 @2,03 và kết quả khác phiên bản nên lấy theo bản đọc đã chỉ định.
- `PL:260` Hull +0,5 ở bản đọc là C+, thắng +0,96R. Bản sao lưu trước ghi là C và có cờ đội hình khác. Dùng nhãn bản đọc trong mọi phân nhóm. Hai dòng thuộc 03/12 và không tác động bản khóa 23–29/11.
- Khoảng 25/11–04/12 có **{DATA['weights']['all']['total']['n']} kèo ngoài thẻ đã chấm**, gồm 319 trong tuần, 5 ngày 01/12 và 60 ngày 02–04/12. Có hai dòng thiếu giá trong tuần và ba dòng nếu tính cả giai đoạn. Cả ba cũng thiếu BA.

### Mục 6 của bản khóa, thử mục 8(a)(b)
''')
check_table('muc_6',lambda s:'A/B bản thử theo AW' if s=='now' else 'A/B theo nhãn tier cách cũ')
old=DATA['old']
add(f'''
So cùng cửa và giá lưu trên **160/175** kèo ngoài thẻ ngày 28–29/11 có cả AW và nhãn cũ. A/B bản thử {compact(old['now'])}. A/B cách cũ {compact(old['old'])}. Chung 11 kèo +5,22R, vào A/B 9 kèo +1,14R, rời A/B 22 kèo −0,37R. Mười lăm dòng thiếu nhãn cũ gồm hai A/B. Tính mọi A/B theo AW thì **22 kèo +6,51R**, nên dòng 20 kèo của bản khóa cần ghi rõ phạm vi. Tier cũ trong AY là nhãn so sánh của mục 8, còn AW đã chịu các bước hạ sau mục 8. Đây là so sánh hồi cứu ở cửa đã lưu, mẫu A/B nhỏ và có trùng kèo.

## 2. Hiệu quả và từng kèo thua

### z theo A1 mục 26

ΣEV lấy EV lúc chốt trong AY. Dùng số chính xác ở hồ sơ khớp dòng, trận, cửa, mốc, giá và EV hiển thị. Tính p = (1 + EV)/giá, SD theo phương sai A1 và z trên cùng tập có EV. Tổng RR và ROI lấy mọi kèo đã chấm của nhóm. Kèo C1 thiếu EV vẫn nằm trong RR, không điền EV bằng 0. z là chỉ báo, do nhiều cửa cùng trận và A1 dùng phương sai hai kết quả cho cả kèo hoàn/nửa.
''')
z_table({k:DATA['groups'][k] for k in ('Tổng','Ưu tiên A/B','Không ưu tiên','TOP','A/B','A','B','C+','C')})
z_table(DATA['markets'],MK.get)
z_table(DATA['ab_markets'],lambda k:'A/B ' + MK[k])
z_table(DATA['handicap'],lambda k:'Chấp bàn ' + k)
add('''
C+ chấp bàn ở bảng trên giả định đồng loạt ½R theo yêu cầu, tổng vốn 2,5R cho 5 cửa. Bảng RR chính vẫn mặc định 1R.

### Lệch thị trường và các cờ

Độ lệch có dấu = xác suất ước tính suy từ EV/giá trừ xác suất bỏ biên **trong AV**. Chữ “Gộp” ở đầu AV thường là mẫu thô. Mốc AV làm tròn đến % nên cửa sát ranh có thể đổi nhóm nếu lấy số chính xác. Quy ước 4 điểm thuộc 4–8 và 8 điểm vẫn thuộc 4–8.
''')
z_table(DATA['gap'],lambda k:k+' điểm' if k!='Thiếu' else 'Thiếu AV bỏ biên hoặc EV')
add('''
Cờ mục 27 và mục 28 chỉ xét 28–29/11, lấy cờ lưu trong AY/BL và bước chấm của hồ sơ khớp. Hai dòng có BK nhưng chưa xác nhận được cờ được ghi riêng. Dòng “trung tính” có xác nhận khi nguồn lưu cho phép. Mục 30(c) được tính riêng.
''')
z_table(DATA['lineup'],lambda k:'Đội hình • '+k)
z_table({f'Mục {m} • {k}':v for m in ('28','30') for k,v in DATA[f'style_{m}'].items() if v['n']})
add('''
### Brier A/B 28–29/11

Cùng 22 kèo A/B có đủ thành phần, trong đó Brier nhị phân dùng 19 kèo thắng/thua đủ. Cột toàn mẫu dùng đích hiệu dụng `(1 + RR)/giá` tương thích với p suy từ EV, giữ cả hoàn và nửa. Kết quả thấp hơn tốt hơn. Mẫu A/B được chọn bằng chính các tín hiệu đang đo và rất nhỏ.
''')
metrics={'ps':'Mẫu thô','psa':'Mẫu đã co','pm':'Mô hình ở giá đã lưu','pf':'Thị trường bỏ biên','pe':'Gộp lúc chốt'}
table(['Thành phần','Brier hiệu dụng (22)','Brier nhị phân (19)'],
      [(lab,dec(DATA['calibration'][k]['soft']['score']),dec(DATA['calibration'][k]['binary']['score'])) for k,lab in metrics.items()])
add('''
### Từng kèo thua của hợp A/B hoặc có nhãn Ưu tiên/TOP

Có 30 kèo ngoài thẻ, gồm cả các nhãn tier C cũ và kèo thua nửa. Cột cuối tóm tắt tín hiệu AU/AV/AY/BK và thực tế AZ. Thiếu diễn biến chi tiết thì chỉ nêu cửa bị phá ở mốc nào và tín hiệu có trước trận. Giá lấy đúng AT, EV hiển thị “—” khi AY thiếu EV.
''')
WHY={
'CL:157':'Mẫu 7/10. AY báo thiếu mũi nhọn Gala, dù hai cánh dự kiến đá (AV). Chỉ 6 góc, Villa có 1. AY còn lưu giá vé 1,81.',
'CL:165':'AY đã hạ C vì giá hết lợi thế nhưng còn nhãn cũ. Como chỉ thắng 1–0.',
'CL:171':'Mẫu 62% sau bỏ hoàn. AY ghi Porto sân khách đá chặt. FT chỉ 1 bàn.',
'CL:185':'AV ghi cửa PSV tăng 1,80 → 1,97 và lấy ngưỡng Real thắng cách ≥3 từ 2/5. PSV dẫn 1–0 H1, thua 1–5 FT.',
'CL:186':'AY ghi mẫu 60% và hòa vốn 55,6%. H1 có 1 bàn, FT có 6.',
'CL:190':'AY ghi hai chiều phân tích trái nhau. Betis thắng 2–0, vượt mốc +1,5.',
'CL:196':'AY đã nhận diện Barça đủ hàng công. Barça ghi 4, Sabah ghi 1.',
'CL:200':'AY ghi biên giá mỏng, nên tìm ≥1,70. FT Slavia 0–1 dù góc 13–0.',
'CL:210':'Lập luận sân nhà và Liverpool vắng trụ cột trong AY không giữ được cửa. FT 0–3.',
'CL:215':'Mẫu 70% theo AY. Inter ghi hai bàn sau H1 0–0, FT 2–0.',
'CL:220':'AY chỉ ghi biên mỏng, tier C. Kèo đồng banh thua với FT 0–1.',
'CL:221':'AY cảnh báo Shakhtar đá chặt dù mẫu 70%. FT 0–1.',
'EL:153':'Kỳ vọng 3,7 góc H1. Chốt chưa có đội hình Beşiktaş. H1 9 góc dù 0–0.',
'EL:157':'Kỳ vọng 8,5. FT 11 góc, AZ có đỏ Diakité nhưng thiếu thời điểm để quy nguyên nhân.',
'EL:162':'Kỳ vọng 8,9. H1 đã 10 góc với Leverkusen dẫn 2–0, FT 12.',
'EL:170':'AY ghi hai bên cùng vắng nhiều trụ cột. Olympiacos dẫn H1 rồi thua 2–4.',
'EL:190':'Chốt Mateta và Nketiah đá chính, giá cửa tăng 1,83 → 1,94. Sociedad có đỏ, FT 1–2.',
'EL:192':'AY lên B khi Mateta/Nketiah đá chính. Cửa thiếu 1 góc, AZ có đỏ Sociedad, chưa rõ tác động.',
'EL:200':'Chốt thiếu nhiều người và Hoffenheim nâng chấp −1,5 → −1,75. Sturm dẫn H1 rồi thua 1–3.',
'EL:201':'Pinnacle nâng tổng 3,5 → 3,75. Vắng người tấn công của Sturm được dùng để giữ cửa Xỉu. FT 4 bàn.',
'EL:205':'Kỳ vọng Juve 1,74 bàn và AY ghi xoay tua. AV cảnh báo mẫu khác trình độ. Juve ghi 4, thắng cách 3.',
'EL:206':'Kỳ vọng 2,8 bàn, Pinnacle hạ mốc theo Xỉu. H1 đã 3 bàn, FT 5.',
'EL:232':'AY dẫn giá Xỉu bàn để hỗ trợ nhận định trận chặt. FT chỉ 2 bàn nhưng 11 góc, 8 của Sunderland.',
'PL:155':'AV ghi cửa dưới chênh 181 Elo. BK không có tín hiệu phản bác đã chấm. Leeds dẫn 2–0 H1, thắng 3–0.',
'PL:207':'AY ghi Bournemouth mệt và có nguy cơ xoay tua. Kỳ vọng Bournemouth nhỉnh góc nhưng FT góc 3–2 cho Fulham, AZ ghi có đỏ.',
'LL:166':'Kỳ vọng 2,5 bàn và ghi chú Atlético mệt. H1 đã 1–3, FT 2–3.',
'LL:181':'Kỳ vọng 3,3 bàn và ghi chú Barça mệt. Barça ghi 5, tổng 6 bàn.',
'LL:182':'Kỳ vọng 9,1 góc và cờ trung tính. BL ghi Barça chuyển tạt thành góc 0,55. H1 8, FT 12.',
'BL:176':'Kỳ vọng 3,5 bàn. FT đúng 4 bàn, nửa Xỉu 4 hoàn và nửa Xỉu 3,5 thua.',
'BL:200':'Kỳ vọng góc 4,9–5, cờ trung tính. BK không phản bác lúc chốt. Bremen thắng góc 7–4, chênh +3.',
'CL:164':'AY dựa giá 2,31 và trọng tài, lưu khác biệt quy đổi. AZ ghi 0 thẻ.',
'CL:169':'AY ghi giá giảm 1,70 → 1,53 và trọng tài sát ngưỡng. AZ có 5 thẻ.',
'CL:179':'AY nâng nhờ mẫu 70% và trọng tài Kovács. AZ ghi 1 thẻ.',
'CL:184':'AY ghi trọng tài phản bác Xỉu và đã để C bỏ qua. AZ có 6 thẻ.',
'CL:199':'AY dựa mẫu 76% bỏ hoàn và trọng tài trên trung bình. AZ có 1 thẻ.',
'CL:209':'AY dựa mẫu 70% và trọng tài. AZ 1 vàng + 1 đỏ trực tiếp, quy đổi 3, dưới 3,5.',
'CL:214':'AY dựa mức trọng tài trên 5,5 thẻ/trận. AZ ghi 0 thẻ.',
}
for i, ids in enumerate([DATA['losses'][0:10],DATA['losses'][10:20],DATA['losses'][20:30],DATA['card_losses']], 1):
    add(f"#### {['Ngoài thẻ • 1/3','Ngoài thẻ • 2/3','Ngoài thẻ • 3/3','Thẻ • nhãn lịch sử'][i-1]}")
    def entries():
        for ident in ids:
            b=R[ident]
            match=b['match'].replace(' (Nhà)','').replace(' (Khách)','')
            tags=''.join(('/ƯT' if b['pri'] else '', '/TOP' if b['top'] else ''))
            yield ident,match,b['pick'],str(b['odds']).replace('.',','),b['t']+tags,pct(b['ev']),b['res'],WHY[ident]
    table(['Tab:dòng','Trận','Cửa','Giá','Tier/nhãn','EV','KQ','Dấu hiệu và thực tế'],entries())
add('''
EV ở bảng lấy từ trường EV chuẩn trong AY. `EL:201` còn có ước tính chốt khoảng +8% ghi trong văn xuôi, bên cạnh trường +9,5%. `EL:190` và `EL:200` ghi EV trước phần hạ từ A xuống B và không lưu EV mới. Dùng +8% cho riêng EL:201 chỉ đổi ΣEV 0,015R. Các trường hợp này không nên hiểu là có xác suất chốt đủ độ chính xác để chấm lại tier.

## 3. Bài học và việc cần duyệt

### Bài học sau trận có nguyên nhân và hồ sơ áp dụng

- **Giá đi ngược lúc chốt, mục 14(1).** `EL:190` tăng giá do tin đội hình và `EL:200` xấu đi ¼ bàn, 2 kèo −2,00R, ROI −100%, z −2,01. `EL:201` cũng ghi mốc tổng dịch ngược, cả ba ca −3,00R, ROI −100%, z −2,33. Đây là vấn đề về tín hiệu lúc chốt có ghi nhận, không chứng minh mỗi kèo thua vì biến động giá. Hai ca chấp đã được ghi vào A1 và bộ chấm mục 14(1). Khi đủ điều kiện, `rules/engine.py:grade` hạ C và `rank` loại khỏi Ưu tiên/TOP. Ca kiểm mục 14(1) đã có trong `rules/kiem_thu.py`. Ba ca lịch sử giữ nguyên. Không suy số TOP thay thế từ ba cửa đã thua.
- **Nhóm thẻ lệch Elo, mục 29.** Sau ghép hồ sơ lịch sử: 17 kèo −8,46R, ROI −49,8%. Chỉ 10 kèo có EV trên Sheet để tính z của mẫu con, xem dòng dưới. `CL:199` Tài 3 chỉ 1 thẻ và `CL:209` Tài 3,5 chỉ 3 thẻ. Mục 29(d) đã chặn ưu tiên trận quá lệch, mục 5 đã siết điều kiện lên B. Chưa có căn cứ điều chỉnh ranh 100/200.
- **Một trận có thể làm thua nhiều cửa.** `EL:200/201` và `EL:205/206` đều có cửa dưới và Xỉu, tổng 4 kèo −4R, ROI −100%, z theo công thức A1 −2,74. A1 14(3) đã ghi tương quan và để **CHỜ DUYỆT**. Không dùng bốn kèo trong hai trận như bốn quan sát độc lập. Chưa có dữ liệu để xác lập điều kiện loại cửa hay cửa thay thế trước trận.
''')
z_table({'Thẻ quá lệch • ghép hồ sơ':DATA['cards_legacy']['Quá lệch'],
         'EL Xỉu góc FT A/B':DATA['evidence']['EL Xỉu góc FT A/B'],
         'EL 27/11 • toàn A/B':DATA['evidence']['EL A/B ngày 27']})
add('''
### Kiểm quy tắc đã áp dụng và các nhóm cần theo dõi

- **Mục 8 và 9, duyệt 10:40 ngày 28/11.** Lịch sử `ffd0454` ghi chặn lệch >8 điểm, yêu cầu C+ có mẫu ≥8, thêm nhãn tier cũ và ưu tiên góc khi EV kém ≤2 điểm cùng tier. Trần thực hiện ở `rules/engine.py:grade`, công thức ở `model.py:evaluate` và `chc_eval`, thứ tự ở `rules/engine.py:rank`. Đã có ca kiểm trong `rules/kiem_thu.py`. Không thể quy riêng số kèo đổi Ưu tiên/TOP cho từng chỉnh sửa vì thiếu đầy đủ ảnh chốt đối chứng ngay trước và sau trên cùng tập kèo.
- **Đối chiếu trần >8 điểm.** Trong 9 tệp `engine_*.json` có 367 bản ghi có giá để xác minh 40/30/30, 0 lệch EV >0,001. Toàn bộ đều có giá hai cửa. Xét riêng trần, 310 lượt bản ghi sau giờ áp, 15 lượt ngoài thẻ trước giờ áp, 0 lỗi trong phạm vi hồ sơ. Có 43 lượt bị chặn, 31 mã dòng duy nhất trong engine vì bản ghi có thể lặp giữa các lượt. Sheet có 31 dòng đã chấm ghi rõ bị chặn, 26 dừng ở C+, 5 về C qua các bước kế tiếp, 0 còn Ưu tiên/TOP. Đối chiếu ví dụ `PL:157` 9,3 điểm, `PL:158` 10,6, `LL:172` 15,2, `BL:203` 12,3, `PL:260` 8,1. `BL:200` A và TOP, lệch khoảng 9,0 điểm, thuộc khung 02:30 trước 10:40.
''')
z_table({lab:DATA['cap'][k] for k,lab in [('block','Bị chặn 28–29/11 và 02–04/12'),('week','Bị chặn trong tuần'),
                                        ('late','Bị chặn 02–04/12'),('retained','A/B giữ lại, lệch ≤8'),('edge','A/B sát trần, >6 đến 8')]})
add('''
- **Lối đá mục 28.** Cờ ủng hộ −6,75R/18, ROI −37,5%, z −1,74. Cờ phản bác mục 30(c) +4,48R/5, ROI +89,6%, z +1,99. Đây là hai nhóm nhỏ và gồm nhiều cửa trên cùng trận. `EL:157/162/232` minh họa Xỉu góc vỡ mốc trước khi áp hệ cờ mới. `LL:182` là ca Xỉu bị vượt mốc dù cờ trung tính. Không đủ diễn biến để quy kết hiệu quả của từng cờ. **CHỜ DUYỆT** kết luận theo dõi, giữ tiêu chí hiện hành.
- **Đội hình mục 27 và chấp bàn.** Cờ ủng hộ 20 kèo +4,66R, ROI +23,3%, z +1,07. Chấp bàn A/B 27 kèo +4,44R, ROI +16,4%, z +0,13 trên 15 EV. Giữ cách dùng tin lực lượng/Agent Reach làm điểm cộng theo 14(8c) và 27(e). Không thấy nhật ký Agent Reach riêng để định lượng tác động của nguồn này.
- **RR âm theo nhóm.** Góc FT/H1 âm ở tổng, còn H1 A/B dương +6,95R/10. Ngày 27/11, Ưu tiên A/B −5,25R/18, thấp hơn cả ngày +1,83R/72. Ngày 29/11, Ưu tiên vẫn +1,08R/12 trong ngày tổng âm. Hồ sơ cấp không có đủ tuần 16–22/11 để xác nhận âm hai tuần liên tiếp.
- **Kết luận 0(k).** Các nguyên nhân rõ ở trên đã có quy tắc xử lý hoặc đã được ghi chờ duyệt. Mẫu mở rộng cho thấy nhóm bị giới hạn >8 có RR đổi chiều giữa hai giai đoạn. Chưa có bài học mới đủ điều kiện 0(k)(1), cũng chưa có đề xuất đổi câu A1, hàm, ngưỡng hay trọng số theo 0(k)(2). Các thử nghiệm ở phần 4 là đối chứng định lượng, không phải đề xuất cài đặt. Do vậy không phát sinh bản sửa A1 hoặc patch. Mã ca kiểm độc lập ở phần 4 chỉ kiểm công thức hiện hành.

## 4. Backtest các mục rà soát 28/11

### (6) So 40/30/30, 30/20/50 và 20/20/60

Giữ nguyên từng cửa và giá AT. Mẫu co = (mẫu thô + thị trường)/2, mô hình suy từ EV mô hình ở đúng giá. Dùng thị trường bỏ biên từ hai giá khớp hoặc xác suất lưu. Nhóm EV ≥5% xét theo EV tính lại của chính phương án, trước lọc tier và trước xếp Ưu tiên/TOP. Brier tính trên tập chung có đủ đầu vào. Số trong ngoặc ở cột n cho biết kèo được thêm và bị loại khỏi nhóm EV ≥5% so với 40/30/30.
''')
whead=['Trọng số','Brier hiệu dụng','Brier nhị phân','n / RR (thêm, bỏ)','ROI','z']
def with_moves(groups):
    return [(a,b,c,f"{d} (+{len(groups[a]['entered'])}, −{len(groups[a]['left'])})",e,fv)
            for a,b,c,d,e,fv in weights_rows(groups)]
for key,title in [('all','25/11–04/12'),('week','25–29/11'),('late','02–04/12')]:
    group=DATA['weights'][key]
    add(f"#### {title} • {group['matched']['n']}/{group['total']['n']} kèo đủ đầu vào")
    table(whead,with_moves(group['weights']))
add(f'''
Còn thiếu 72 kèo C1 vì dữ liệu chốt không đủ bộ xác suất để trộn trên cùng cửa. Có {DATA['weights']['all']['sources']['Sheet (làm tròn)']} dòng dùng số tròn từ Sheet, gồm EL:190 và EL:200. Nhóm sát 5% có thể đổi nếu có số thô. Ngày 01/12 có 5 kèo đủ đầu vào và không cửa nào đạt 5% ở cả ba phương án. 30/20/50 cho RR nhóm chọn cao nhất cả giai đoạn, trong khi 20/20/60 có Brier thấp nhất toàn kỳ và 40/30/30 đứng đầu Brier ngày 02–04/12. Chênh Brier toàn kỳ dưới 0,0006. Nhóm EV ≥5% ngày 02–04/12 chỉ có 8–23 kèo. Chưa đủ để chọn trọng số mới.

#### Đối chiếu trên hồ sơ repo
''')
arch=DATA['archive']['groups']['all']
add(f'''
Nối từng cửa trong `ket_qua_*.json` với `engine_*.json` khi mốc, cửa, giá và kết quả khớp. Repo có **{arch['total']['n']}** cửa ngoài thẻ đã chấm và **{arch['matched']['n']}** đủ bộ xác suất. Trong đó 94 cửa đủ trong tuần, 5 ngày 01/12, 0 ngày 02–04/12 vì repo thiếu `ket_qua_02-12.json`, `ket_qua_03-12.json`, `ket_qua_04-12.json`. Phần mở rộng 02–04/12 dùng BA từ Sheet. Hai nguồn có nhiều cửa trùng nên không cộng mẫu. 6 cửa `ket_qua_sang_28-11.json` có EV lúc chốt nhưng thiếu engine cùng EV để phục hồi bộ thành phần.
''')
table(whead,with_moves(arch['weights']))
add('''
### (8) Điều chỉnh mẫu theo Elo đối thủ

Chưa đủ để chạy đối chứng Elo từng trận. `results/phong_do_*.json` có 640 dòng trận mẫu (lượt theo đội mục tiêu) của 32 trận sắp đá, đã lưu đối thủ và ngày nhưng thiếu Elo theo ngày của từng đối thủ. Các bản ghi H/A cũ trong engine thường bỏ tên và ngày. `elo/elo_all.json` là ảnh ClubElo theo lần cập nhật, không có chuỗi lịch sử. `khuon/nap.py:elo_club` khớp tên để lấy Elo trong ảnh đó. J1 còn dùng Elo ước tính từ BXH cho cặp đang phân tích. Cần ID đội/đối thủ của 10 trận mỗi bên, ngày chính xác và Elo hai đội trước từng trận (hoặc BXH lịch sử đồng thang cho J1/ACL) để thử mà không đưa thông tin về sau vào mẫu.

### (9) Mẫu 10 trận giảm dần

Thử (0,9^i) với trận mới nhất (i=0). Mỗi đội giữ 10 trận của đúng cửa và mốc. Giữ quy tắc `model.rate` bỏ hoàn, thắng nửa góp 0,5, thua nửa góp 0 vào tử. Chỉ nhận chuỗi tái dựng khớp tỷ lệ mẫu lưu trong sai số hiển thị. Dùng H/A của engine hoặc bảng phong độ có ngày. Giữ nguyên mô hình và thị trường, chỉ đổi phần mẫu của công thức 40/30/30. Đây là phép thử phần mẫu, không đổi trọng số mô hình tách sân ở mục 20 hoặc kiểm tra 5 trận ở 14(8b).
''')
table(['Giai đoạn','Cách tính','Brier hiệu dụng','Brier nhị phân','n EV ≥5% / RR','ROI','z'],
      [(period,*row) for key,period in [('all','25/11–04/12 (237)'),('week','Tuần (172)'),('late','02–04/12 (60)')]
       for row in weights_rows({{'equal':'Đều','recency':'Giảm dần'}[k]:v for k,v in DATA['recency']['groups'][key].items()})])
add('''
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
''')

(OUT / 'bao_cao.md').write_text('\n'.join(lines)+'\n')

summary = [
    '01. Tuần 23–29/11: +12,23R / 319 kèo ngoài thẻ, ROI +3,8%.',
    '02. Kết quả: 169T*–138B*–12H, khớp bản khóa.',
    '03. Ưu tiên A/B: +12,12R / 62. TOP: +5,05R / 26.',
    '04. Tier, ngày, giải và thị trường đều khớp.',
    '05. Chấp góc FT: +4,01R / 35. A/B: −1,19R / 3.',
    '06. Thẻ: −5,94R / 59. Quá lệch Elo: −8,46R / 17 sau ghép hồ sơ.',
    '07. Bỏ hai dòng thiếu giá và chưa chấm trong tuần, ba dòng đến 04/12.',
    '08. Bản thử mục 8: +6,36R / 20 so +4,84R / 33 trên 160 dòng có tier cũ.',
    '09. Đã liệt kê 30 kèo thua ngoài thẻ và 7 kèo thẻ có nhãn lịch sử.',
    '10. EL 27/11 có ba ca giá/mốc đi ngược: −3,00R, z −2,33.',
    '11. Trọng số khớp 367 bản ghi có giá. Kiểm trần 310 lượt sau giờ áp, 0 lỗi.',
    '12. So trọng số trên 312/384 kèo. 30/20/50 cho +13,02R / 60 cửa EV ≥5%.',
    '13. Thử giảm dần trên 237 kèo, chênh Brier nhỏ. Chưa thử Elo theo ngày.',
    '14. Hai ca kiểm độc lập và 97 ca kiểm sẵn có đều đạt.',
    '15. Báo cáo, JSON và mã tái lập ở /tmp/tuan/out. Chưa đề xuất đổi quy tắc.',
]
print('\n'.join(summary))
