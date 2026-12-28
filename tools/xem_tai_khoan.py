"""Xem số dư và các giao dịch mới nhất của một tài khoản trong bộ dữ liệu FinLab.

Dùng ở TH4 để lấy dữ liệu đưa vào web/vi.html.
Cách chạy:  python tools/xem_tai_khoan.py TK00366 [số_giao_dịch]
Tác giả: Tánh Nguyễn – CSE703179
"""
import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def vnd(n):
    return f"{int(n):,}".replace(",", ".") + " ₫"


def main(tk, n=8):
    with open(DATA / "accounts.csv", encoding="utf-8") as f:
        acc = next((r for r in csv.DictReader(f) if r["account_id"] == tk), None)
    if acc is None:
        sys.exit(f"Không tìm thấy tài khoản {tk}")
    print(f"{tk} · {acc['loai_tai_khoan']} · •••• {acc['so_tai_khoan'][-4:]}")
    print(f"Số dư: {vnd(acc['so_du'])} · Hạn mức ngày: {vnd(acc['han_muc_ngay'])}")
    with open(DATA / "transactions.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["account_id"] == tk]
    rows.sort(key=lambda r: r["thoi_gian"], reverse=True)
    print(f"{n} giao dịch mới nhất / {len(rows)}:")
    for r in rows[:n]:
        dau = "−" if r["huong"] == "Chi" else "+"
        print(f"  {r['thoi_gian'][:16]}  {r['kenh']:<16} {dau}{vnd(r['so_tien']):>14}  {r['trang_thai']}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Cách dùng: python tools/xem_tai_khoan.py <account_id> [n]")
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8)
