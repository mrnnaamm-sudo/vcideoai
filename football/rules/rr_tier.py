"""A1 mục 17 (Nam 18/12/2026, mọi tab kèo): RR ĐO THEO TIER – vốn mỗi kèo theo tier của chính kèo.

Tier A = 1,5R; Tier B = 1R; Tier C+ = 0,5R; Tier C = 0,25R (kèo không có tier tính như C).
RR một kèo = vốn × kết quả 1R (thắng odds−1; thắng nửa (odds−1)/2; hoàn 0; thua nửa −0,5; thua −1).
ROI nhóm = tổng RR / tổng vốn đã chốt.
Áp cho kèo có ngày đá (giờ VN) từ 18/12/2026; kèo trước ngày đó giữ 1R/kèo (không chấm lại lịch sử).
Dùng chung cho RR ngày (khuon/ket_qua.py, khung A5 khuon/hien_thi.them_rr_tier), RR tuần và mục 35 (rules/doi_tier.py).
R GỢI Ý mục 37 (tiền thật Nam tham khảo) là việc khác, không dùng bảng này.
"""
import datetime as dt
import re

VON_TIER = {'A': 1.5, 'B': 1.0, 'C+': 0.5, 'C': 0.25}
VON_MAC_DINH = 0.25
NGAY_AP = dt.date(2026, 12, 18)
NGAY_AP_SERIAL = (NGAY_AP - dt.date(1899, 12, 30)).days   # 46374: số ngày Google Sheets
XONG = ('Thắng', 'Thua', 'Hoàn')


def _ngay(x):
    if x is None:
        return None
    if isinstance(x, dt.datetime):
        return x.date()
    if isinstance(x, dt.date):
        return x
    return dt.date.fromisoformat(str(x)[:10])


def von(tier, ngay=None):
    """Vốn (R) của một kèo theo tier; ngày đá trước NGAY_AP → 1R. ngay=None coi như đã áp."""
    d = _ngay(ngay)
    if d is not None and d < NGAY_AP:
        return 1.0
    return VON_TIER.get(str(tier or '').strip(), VON_MAC_DINH)


def rr_1r(res, odds):
    """Kết quả 1R của kèo (mục 17); chưa có kết quả hoặc thiếu giá → None."""
    res = str(res or '')
    if not res.startswith(XONG) or not odds:
        return None
    if res.startswith('Thắng nửa'):
        return (odds - 1) / 2
    if res.startswith('Thua nửa'):
        return -0.5
    return odds - 1 if res.startswith('Thắng') else -1.0 if res.startswith('Thua') else 0.0


def rr(res, odds, tier, ngay=None):
    """RR theo tier = vốn × RR 1R."""
    x = rr_1r(res, odds)
    return None if x is None else x * von(tier, ngay)


def nhan_von(ngay=None):
    d = _ngay(ngay)
    if d is not None and d < NGAY_AP:
        return '1R/kèo (trước 18/12)'
    return 'R theo tier: A 1,5 • B 1 • C+ 0,5 • C 0,25'


# ---------------- Khung A5 trên Sheet (bảng RR ngày) ----------------
TIEU_DE_NHOM_CU = 'HSTACK("Nhóm (1R/kèo)"'
TIEU_DE_NHOM = 'HSTACK("Nhóm (R theo tier: A 1,5 • B 1 • C+ 0,5 • C 0,25; trước 18/12: 1R)"'
PL_CU = ('pl;IF(REGEXMATCH(kq;"^Thắng nửa");(od-1)/2;IF(REGEXMATCH(kq;"^Thắng");od-1;'
         'IF(REGEXMATCH(kq;"^Thua nửa");-0,5;IF(REGEXMATCH(kq;"^Thua");-1;0))));')
FF_CU = ('n;w+l+h;s;SUM(m*dd*(od>1)*pl);HSTACK(lbl;w;l;h;p;n;rr(s;n);IF(n=0;"";TEXT(s/n;"0.0%")))));')
FF_MOI = ('n;w+l+h;s;SUM(m*dd*(od>1)*pl);v;SUM(m*dd*(od>1)*chot*vn);'
          'HSTACK(lbl;w;l;h;p;n;rr(s;n);IF(v=0;"";TEXT(s/v;"0.0%")))));')
FF_MOI_38 = 'v;SUM(m*dd*(xO>1)*xC*xV);HSTACK(lbl;w;l;h;p;n;rr(s;n);IF(v=0;"";TEXT(s/v;"0.0%"))'
DAU_HIEU = 'vn;IF('
CT_35_CU = '"RR 1R";"Đánh giá"'
CT_35_MOI = '"RR theo tier";"Đánh giá"'


def _cot(formula, mau):
    m = re.search(mau, formula)
    if not m:
        raise ValueError('C17.9 A5: không thấy cột ' + mau)
    return m[1]


def them_rr_tier(formula):
    """Đổi bảng RR theo nhóm của khung A5 sang RR theo tier (mục 17, từ 18/12): pl = RR 1R × vốn tier,
    ROI = tổng RR / tổng vốn. Chạy lại không đổi; công thức không có bảng RR → giữ nguyên."""
    if DAU_HIEU in formula or PL_CU not in formula:
        return formula
    if formula.count(PL_CU) != 1 or formula.count(FF_CU) != 1:
        raise ValueError('C17.9 A5: không thấy đúng 1 định nghĩa pl/ff của bảng RR để đổi sang RR theo tier')
    tier = _cot(formula, r'ff\("Tier A \(trừ thẻ\)";\((\$[A-Z]+\$150:\$[A-Z]+\$\d+)="A"\)')
    ngay = _cot(formula, r'dd;(\$[A-Z]+\$150:\$[A-Z]+\$\d+)=')
    vn = (f'vn;IF(IFERROR(1*{ngay};0)>={NGAY_AP_SERIAL};IF({tier}="A";1,5;IF({tier}="B";1;'
          f'IF({tier}="C+";0,5;0,25)));1);')
    out = formula.replace(PL_CU, vn + 'plgoc;' + PL_CU[3:] + 'pl;plgoc*vn;')
    out = out.replace(FF_CU, FF_MOI).replace(TIEU_DE_NHOM_CU, TIEU_DE_NHOM).replace(CT_35_CU, CT_35_MOI)
    return out


def loi_rr_tier(formula):
    """Cổng C17.9: khung chuẩn A5 phải đo RR theo tier."""
    f = str(formula)
    if 'BẢNG RR THEO NHÓM' not in f or 'ff;LAMBDA(' not in f:   # chỉ khung thật có bảng RR tính bằng ff
        return []
    errs = []
    ff_ok = FF_MOI in f or FF_MOI_38 in f   # mục 38: ff tách thành gg(…;xK;xO;xP;xV;xC) dùng chung 2 dòng/nhóm
    if DAU_HIEU not in f or 'pl;plgoc*vn;' not in f or not ff_ok:
        errs.append('C17.9 A5 bảng RR chưa tính theo tier (A 1,5R • B 1R • C+ 0,5R • C 0,25R)')
    return errs
