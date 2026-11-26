#!/usr/bin/env python3
"""Tra cứu kho tài liệu dự án (du-an/).

  du_an.py ds                         danh sách dự án
  du_an.py tim <slug> <tu khoa...>    tìm tài nguyên (tai-nguyen.json) và số liệu (du-an.json)
  du_an.py so-lieu <slug> [muc]       in một mục của du-an.json (vd. tien_ich, gia, chinh_sach)
  du_an.py video <slug>               câu được nói / không được nói + tài nguyên chiếu được
  du_an.py kiem-tra [slug]            kiểm tra cấu trúc và trường bắt buộc

Chỉ dùng thư viện chuẩn. Tìm kiếm không phân biệt hoa thường và dấu tiếng Việt.
"""
import json, os, sys, unicodedata

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "du-an")
CAN_CO = ["README.md", "ho-so.md", "du-an.json", "tai-nguyen.json"]
NHOM = {"00-tong", "01-phap-ly", "02-chinh-sach", "03-mat-bang", "04-phoi-canh", "05-tien-ich-ky-thuat",
        "06-vi-tri-ban-do", "07-thuong-hieu", "08-video-media", "09-dao-tao", "10-ho-so-noi-bo"}
VIDEO = {"duoc", "che-thong-tin", "khong"}


def khong_dau(s):
    s = unicodedata.normalize("NFD", str(s).lower()).replace("đ", "d")
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def ds_du_an():
    return sorted(d for d in os.listdir(ROOT) if not d.startswith(("_", ".")) and os.path.isdir(os.path.join(ROOT, d)))


def doc(slug, ten):
    p = os.path.join(ROOT, slug, ten)
    if not os.path.exists(p):
        sys.exit(f"không có {p}")
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def duyet(obj, duong=""):
    """trả về (đường dẫn, giá trị lá) của mọi lá trong JSON"""
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from duyet(v, f"{duong}.{k}" if duong else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from duyet(v, f"{duong}[{i}]")
    else:
        yield duong, obj


def tim(slug, tu):
    q = [khong_dau(t) for t in tu]
    hit = lambda s: all(t in khong_dau(s) for t in q)
    print("== Tài nguyên")
    for r in doc(slug, "tai-nguyen.json")["tai_nguyen"]:
        if hit(" ".join([r.get("ten", ""), r.get("mo_ta", ""), r.get("nhom", ""), " ".join(r.get("tags", []))])):
            print(f"- [{r['nhom']}] {r['ten']} ({r['loai']}, video: {r['dung_cho_video']})\n  {r.get('url') or '(không có link)'}"
                  + (f"\n  ghi chú: {r['ghi_chu']}" if r.get("ghi_chu") else ""))
    print("== Số liệu")
    for duong, v in duyet(doc(slug, "du-an.json")):
        if hit(f"{duong} {v}"):
            print(f"- {duong}: {v}")


def so_lieu(slug, muc=None):
    d = doc(slug, "du-an.json")
    if muc is None:
        print("Các mục:", ", ".join(d))
        return
    if muc not in d:
        sys.exit(f"không có mục {muc!r}; có: {', '.join(d)}")
    print(json.dumps(d[muc], ensure_ascii=False, indent=1))


def video(slug):
    d = doc(slug, "du-an.json").get("cho_video", {})
    print("ĐƯỢC NÓI:")
    for s in d.get("duoc_noi", []):
        print(" +", s)
    print("KHÔNG NÓI:")
    for s in d.get("khong_noi", []):
        print(" -", s)
    if d.get("ghi_chu_hinh"):
        print("HÌNH:", d["ghi_chu_hinh"])
    print("CẦN KIỂM CHỨNG (không đưa lên màn hình):")
    for duong, v in duyet(doc(slug, "du-an.json")):
        if duong.endswith("trang_thai") and v == "can_kiem_chung":
            print(" ?", duong.rsplit(".", 1)[0])
    print("TÀI NGUYÊN CHIẾU ĐƯỢC:")
    for r in doc(slug, "tai-nguyen.json")["tai_nguyen"]:
        if r["dung_cho_video"] != "khong":
            print(f" * {r['ten']} [{r['dung_cho_video']}] {r.get('url') or ''}")


def kiem_tra(slugs):
    loi = 0
    for slug in slugs:
        thu_muc = os.path.join(ROOT, slug)
        for f in CAN_CO:
            if not os.path.exists(os.path.join(thu_muc, f)):
                print(f"{slug}: thiếu {f}"); loi += 1
        try:
            tn = doc(slug, "tai-nguyen.json")["tai_nguyen"]
            dj = doc(slug, "du-an.json")
        except (json.JSONDecodeError, KeyError) as e:
            print(f"{slug}: JSON lỗi: {e}"); loi += 1; continue
        ids = set()
        for r in tn:
            for k in ("id", "ten", "nhom", "loai", "dung_cho_video"):
                if not r.get(k):
                    print(f"{slug}: tài nguyên {r.get('id')!r} thiếu {k}"); loi += 1
            if r.get("nhom") and r["nhom"] not in NHOM:
                print(f"{slug}: {r['id']} nhóm lạ {r['nhom']!r}"); loi += 1
            if r.get("dung_cho_video") and r["dung_cho_video"] not in VIDEO:
                print(f"{slug}: {r['id']} dung_cho_video lạ {r['dung_cho_video']!r}"); loi += 1
            if r.get("id") in ids:
                print(f"{slug}: id trùng {r['id']}"); loi += 1
            ids.add(r.get("id"))
        if "cho_video" not in dj:
            print(f"{slug}: du-an.json thiếu cho_video"); loi += 1
        print(f"{slug}: {len(tn)} tài nguyên, {sum(1 for _ in duyet(dj))} số liệu")
    print("OK" if not loi else f"{loi} lỗi")
    return loi


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0
    lenh, du = a[0], a[1:]
    if lenh == "ds":
        print("\n".join(ds_du_an()))
    elif lenh == "tim" and len(du) >= 2:
        tim(du[0], du[1:])
    elif lenh == "so-lieu" and du:
        so_lieu(du[0], du[1] if len(du) > 1 else None)
    elif lenh == "video" and du:
        video(du[0])
    elif lenh == "kiem-tra":
        return 1 if kiem_tra(du or ds_du_an()) else 0
    else:
        print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
