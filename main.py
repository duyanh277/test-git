import tkinter as tk

# 1. Khởi tạo cửa sổ gốc
root = tk.Tk()
root.title("CAO BẰNG MẢNH ĐẤT TRỮ TÌNH")
root.geometry("500x500")

# 2. Tạo thành phần hiển thị văn bản (Label)
nhan_chao = tk.Label(root, text="Alo - VŨ À VŨ, EM LÀ VŨ PHẢI KHÔNG?!")
nhan_chao.pack(pady=50) # Đưa nhãn vào cửa sổ và tạo khoảng cách lề

# 3. Duy trì cửa sổ (Vòng lặp chính)
root.mainloop()
