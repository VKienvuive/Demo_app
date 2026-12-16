import tkinter as tk
from tkinter import ttk, messagebox
import psutil

from config import MAU_NEN_CHINH, MAU_NEN_TAB, NGUONG_PIN_YEU, trang_thai
from database import init_db, log_row
from hardware import detect_cpu_power
from tabs import (build_monitor, update_monitor, build_health,
                  build_history, load_history, build_stats, load_days)
from ui_widgets import label

cua_so = nhan_trang_thai = khung_tab = None

def on_tab(su_kien=None):
    chi_so_tab = khung_tab.index("current")
    if chi_so_tab == 2:
        load_history()
    elif chi_so_tab == 3:
        load_days()

def tick():
    cua_so.after(2000, tick)
    thong_tin_pin = psutil.sensors_battery()
    phan_tram_cpu = psutil.cpu_percent()
    trang_thai["co_pin"] = thong_tin_pin is not None
    trang_thai["cong_suat"] = round(8 + phan_tram_cpu / 100 * (trang_thai["cong_suat_tdp"] - 8), 1)
    thoi_gian_con = "Không có pin"
    if thong_tin_pin:
        trang_thai["phan_tram"] = round(thong_tin_pin.percent, 1)
        trang_thai["dang_sac"] = thong_tin_pin.power_plugged is not False
        thoi_gian_con = "Đang cắm sạc" if trang_thai["dang_sac"] else (
            f"{thong_tin_pin.secsleft // 3600}h {thong_tin_pin.secsleft % 3600 // 60}m"
            if thong_tin_pin.secsleft > 0 else "Đang tính..."
        )

    pin_yeu = trang_thai["co_pin"] and not trang_thai["dang_sac"] and trang_thai["phan_tram"] <= NGUONG_PIN_YEU
    update_monitor(thong_tin_pin is not None, thoi_gian_con, phan_tram_cpu, psutil.virtual_memory().percent, pin_yeu)
    nhan_trang_thai.config(text="⚡ Đang cắm sạc" if trang_thai["dang_sac"] else "🔋 Đang dùng pin")

    canh_bao_dau = pin_yeu and not trang_thai["da_canh_bao"]
    trang_thai["da_canh_bao"] = pin_yeu
    if canh_bao_dau:
        messagebox.showwarning("Pin yếu", f"Pin còn {trang_thai['phan_tram']:g}%, hãy cắm sạc!")

def log():
    cua_so.after(10000, log)
    if trang_thai["co_pin"]:
        log_row(trang_thai["phan_tram"], trang_thai["cong_suat"], trang_thai["dang_sac"])

def main():
    global cua_so, nhan_trang_thai, khung_tab
    detect_cpu_power()
    init_db()
    cua_so = tk.Tk()
    cua_so.title("Laptop Energy Monitor")
    cua_so.geometry(f"1000x{min(820, cua_so.winfo_screenheight() - 80)}")
    cua_so.configure(bg=MAU_NEN_CHINH)

    ttk.Style(cua_so).theme_use("clam")
    thanh_tieu_de = tk.Frame(cua_so, bg=MAU_NEN_CHINH)
    thanh_tieu_de.pack(fill="x", padx=20, pady=12)
    label(thanh_tieu_de, "⚡ Giám sát & phân tích điện năng", 16, "white", True).pack(side="left")
    nhan_trang_thai = label(thanh_tieu_de, "", 11, "#93c5fd", True)
    nhan_trang_thai.pack(side="right")
    label(
        cua_so, f"CPU: {trang_thai['ten_cpu']} | {trang_thai['quy_tac_cpu']}", 9, "#93c5fd"
    ).pack(anchor="w", padx=22, pady=(0, 6))

    khung_tab = ttk.Notebook(cua_so)
    khung_tab.pack(fill="both", expand=True, padx=12, pady=(0, 12))
    for ten_tab, ham_dung_tab in (
        ("⚡ Giám sát", build_monitor),
        ("🔋 Sức khỏe pin", build_health),
        ("📋 Lịch sử", build_history),
        ("📈 Thống kê", build_stats)
    ):
        trang_tab = tk.Frame(khung_tab, bg=MAU_NEN_TAB)
        khung_tab.add(trang_tab, text=ten_tab)
        ham_dung_tab(trang_tab)
    khung_tab.bind("<<NotebookTabChanged>>", on_tab)
    tick()
    log()
    cua_so.mainloop()

if __name__ == "__main__":
    main()