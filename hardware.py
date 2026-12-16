import os, re, subprocess, tempfile
from config import BANG_CONG_SUAT_CPU, trang_thai

def detect_cpu_power():
    """Đọc tên CPU Windows và ước tính mức công suất theo hậu tố."""
    try:
        ket_qua = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "(Get-CimInstance Win32_Processor | Select-Object -First 1 -ExpandProperty Name)"],
            capture_output=True, text=True, timeout=8,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
        )
        ten_cpu = ket_qua.stdout.strip()
        trang_thai["ten_cpu"] = ten_cpu
        ten_thuong = ten_cpu.lower()
        hang_sx = (
            "intel" if "intel" in ten_thuong or "core" in ten_thuong
            else "amd" if "amd" in ten_thuong or "ryzen" in ten_thuong
            else None
        )

        khop_mau = re.search(r"\b\d{3,5}(HX|HS|HK|HQ|[YUVPH])\b", ten_cpu, re.I)
        if not khop_mau and hang_sx == "amd":
            khop_mau = re.search(r"\bAI\s+\d+\s+(HX|HS|H)\s+\d{3}\b", ten_cpu, re.I)

        hau_to = khop_mau.group(1).upper() if khop_mau else ""
        if not hau_to and hang_sx == "intel" and re.search(r"\b\d{4}G[147]\b", ten_cpu, re.I):
            hau_to = "U"

        if hang_sx and hau_to in BANG_CONG_SUAT_CPU[hang_sx]:
            trang_thai["cong_suat_tdp"] = BANG_CONG_SUAT_CPU[hang_sx][hau_to]
            trang_thai["quy_tac_cpu"] = (
                f"Hậu tố {hau_to} ({hang_sx.upper()}): dùng mức ước tính {trang_thai['cong_suat_tdp']:g} W"
            )
        else:
            trang_thai["quy_tac_cpu"] = "Không nhận diện được hậu tố; dùng mức dự phòng 45 W"
    except Exception:
        trang_thai["quy_tac_cpu"] = "Không đọc được tên CPU; dùng mức dự phòng 45 W"

def scan_battery_health():
    """Trả về bộ (dung_luong_thiet_ke, dung_luong_sac_day, ty_le_pin) từ báo cáo pin Windows."""
    tep_tam = os.path.join(tempfile.gettempdir(), "battery.xml")
    subprocess.run(["powercfg", "/batteryreport", "/xml", "/output", tep_tam], check=True,
                   capture_output=True, timeout=30, creationflags=0x08000000)
    du_lieu_tho = open(tep_tam, "rb").read()
    noi_dung_xml = du_lieu_tho.decode("utf-16" if du_lieu_tho[:2] == b"\xff\xfe" else "utf-8", "ignore")
    dung_luong_thiet_ke = int(re.search(r"<DesignCapacity>(\d+)", noi_dung_xml).group(1))
    dung_luong_sac_day = int(re.search(r"<FullChargeCapacity>(\d+)", noi_dung_xml).group(1))
    return dung_luong_thiet_ke, dung_luong_sac_day, dung_luong_sac_day / dung_luong_thiet_ke * 100