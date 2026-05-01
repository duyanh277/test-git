import tkinter as tk
from tkinter import messagebox
from datetime import datetime as dt
def xu_ly_du_lieu():
# 1. Lấy dữ liệu từ ô nhập bằng phương thức .get()
    mssv = o_nhap_ma_sv.get()
    ho_ten = o_nhap_ho_ten.get()
    thoi_gian = dt.now().strftime("%H:%M:%S") # Lấy thời gian hiện tại
    
    # 2. In ra Terminal để lập trình viên kiểm tra
    print(f"Dữ liệu nhận được: MSSV: {mssv} - Họ tên: {ho_ten}")
    
    # 3. Cập nhật trực tiếp lên giao diện (Label kết quả)
    # ktra khoang trong
    if ho_ten == "" or mssv == "":
        messagebox.showerror("Lỗi", "Vui lòng không để trống thông tin sinh viên!")
        nhan_ket_qua.config(text="THIEU THONG TIN", fg="red")
        return # Thoát hàm sớm, không xử lý tiếp

    # Kiểm tra MSSV phải là số (Yêu cầu 2)
    if not mssv.isdigit():
        messagebox.showerror("Lỗi định dạng", "Mã sinh viên phải là ký tự số!")
        nhan_ket_qua.config(text="Lỗi: MSSV không hợp lệ", fg="red")
        return

    # --- NẾU DỮ LIỆU HỢP LỆ ---

    # 2. In ra Terminal với thời gian (Yêu cầu 3)
    print(f"[{thoi_gian}] Đã nhận: MSSV {mssv} - Tên: {ho_ten}")
    
    # 3. Cập nhật lên Label cho người dùng thấy
    nhan_ket_qua.config(text=f"Thành công: Đã nhận dữ liệu của {ho_ten}", fg="green")
    
    # 4. Xóa trắng ô nhập liệu (Yêu cầu 1)
    o_nhap_ma_sv.delete(0, tk.END)
    o_nhap_ho_ten.delete(0, tk.END)

root = tk.Tk()
root.title("Quản lý Sinh viên - UHL")
root.geometry("500x500")
root.columnconfigure(1, weight=1)

# --- PHẦN GIAO DIỆN (Giữ nguyên từ Lộ trình 3) ---
tk.Label(root, text="Mã sinh viên:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
o_nhap_ma_sv = tk.Entry(root)
o_nhap_ma_sv.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

tk.Label(root, text="Họ và tên:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
o_nhap_ho_ten = tk.Entry(root)
o_nhap_ho_ten.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
# --- PHẦN MỚI: NÚT BẤM VÀ KẾT QUẢ ---
# Nút bấm có tham số 'command' kết nối tới hàm xử lý
nut_xac_nhan = tk.Button(
    root,
    text="Xác nhận điểm danh",
    command=xu_ly_du_lieu,
    bg="#007bff",
    fg="white",
    font=("Arial", 10, "bold"))
nut_xac_nhan.grid(row=2, column=0, columnspan=2, pady=10)
# Nhãn hiển thị kết quả ngay trên giao diện
nhan_ket_qua = tk.Label(root, text="Chưa có dữ liệu", font=("Time New Roman", 10, "italic"))
nhan_ket_qua.grid(row=3, column=0, columnspan=2, pady=20)
root.mainloop()

