import tkinter as tk
root = tk.Tk()
root.title("Thẻ Sinh Viên Số")
root.geometry("400x300")
root.configure(bg="#f8f9fa")

# 1. Nhãn tiêu đề với Phông chữ và Màu sắc
nhan_truong = tk.Label(
    root, 
    text="TRƯỜNG ĐẠI HỌC HẠ LONG", 
    font=("Time New Roman", 20, "bold"), 
    fg="white", 
    bg="#0678ea",
)
nhan_truong.pack(fill="x", pady=10) # fill="x" để màu nền trải rộng hết chiều ngang, pady chiều dài
nhan_khoa = tk.Label(
    root,
    text="KHOA CÔNG NGHỆ THÔNG TIN",
    font=("Time New Roman", 14, "italic"),
    fg="white",
    bg="#00ff5e",
)
nhan_khoa.pack(fill="x", pady=5) 
# 2. Nhãn hiển thị họ tên
nhan_ten = tk.Label(root, text="Họ tên: Nguyễn Văn A", font=("Time New Roman", 12))
nhan_ten.pack(pady=5)
# 3. Nhãn hiển thị MSSV với màu đỏ nổi bật
nhan_msv = tk.Label(root, text="MSSV: 22010001", font=("Time New Roman", 12), fg="red")
nhan_msv.pack(pady=5)
# 4. Tạo nút bấm để thoát chương trình
nut_thoat = tk.Button(
    root, 
    text="Đóng ứng dụng", 
    command=root.destroy, 
    bg="#dc3545", # Màu đỏ cảnh báo
    fg="white",
    width=20,
    height=2
)
nut_thoat.pack(pady=20)
root.mainloop()
