import pandas as pd
# Tất cả dữ liệu gói gọn trong 1 DataFrame
df = pd.DataFrame({
    'Ten': ['Hieu', 'Hoa', 'Nam', 'Mai', 'Dat'],
    'Toan': [8.5, 6.0, 7.5, 9.0, 5.0],
    'Ly': [7.0, 8.0, 6.5, 8.5, 4.5]
})

# 1. Tính TB — tạo cột mới trực tiếp
df['TB'] = (df['Toan'] + df['Ly']) / 2
print(df)  # Hiển thị bảng đẹp!

# 2. Tìm SV giỏi nhất — 1 dòng code!
sv_gioi = df.loc[df['TB'].idxmax()]
print(f'\nSV giỏi nhất: {sv_gioi["Ten"]} — TB: {sv_gioi["TB"]}')

# 3. Lọc SV >= 7.0 — Boolean filter trong DataFrame
print('\nSV có TB >= 7.0:')
print(df[df['TB'] >= 7.0])
print("duyanh dz")
df.to_csv('.\\PYTHON BASIC\\diem.csv', index=False)  # Lưu DataFrame vào file CSV, không lưu chỉ số
