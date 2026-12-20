import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm tổng kết cuat 10 sinh viên")

data = {
    "Ho_ten":[
        "Nguyễn Minh Anh", "Trần Bảo Hiếu",
        "Lê Ngọc Như", "Phạm Hoàng Dũng",
        "Võ Thủy Hà", "Đặng Khánh Như",
        "Đỗ Minh Phúc", "Nguyễn Hà Trang",
        "Bùi Minh Triết", "Nguyễn Hồng Ngọc"
    ],
    "Chuyen_can":[9.0, 8.5, 6.8, 8.0,8.5, 9.5, 7.0, 10, 7.5,8.8],
    "Giua_ki":[8.8, 9.0, 7.8, 9.4, 9.3, 8.5, 8.0, 7.8, 9.5, 9.0],
    "Cuoi_ki":[7.0, 9.0, 8.7, 9.3, 9.0, 7.5, 8.5, 8.8, 9.3, 9.0]
}
df = pd.DataFrame(data)

df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ki"]
    + 0.5 * df["Cuoi_ki"]
)
def xep_loai(diem):
  if diem >= 8.5:
    return "Giỏi"
  elif diem >= 7.0:
    return "Khá"
  elif diem >= 5.0:
    return "Trung bình"
  else:
    return "Yếu"
df["""Xep_loai"] = df["Tong_ket"].apply(xep_loai)
st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

st.subheader("2. Thống kê kết quả")
col1, col2,col3 = st.columns(3)

col1.metric("Điểm trung bình", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{cao_nhat['Tong_ket']:.2f}")
col3.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

st.write("Sinh vien cao nhất:", cao_nhat["Ho_ten"])
st.write("Sinh vien thap nhat:", thap_nhat["Ho_ten"])

st.subheader("3. Tra cứu điểm sinh viên")

ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kì:", sv["Giua_ki"])
st.write("Điểm cuối kì:", sv["Cuoi_ki"])
st.write("Điểm tổng kết:", round(sv["Tong_ket"],2))
st.write("Xếp loại:", sv["Xep_loai"])

st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(df["Ho_ten"], df["Tong_ket"], color="skyblue")
ax.set_ylim(0,10)
ax.set_ylabel("Điểm tổng kết")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)

st.markdown("---")
st.caption("Người thực hiện:[Châu Ngọc Như Quỳnh]|MSSV:[049308014949]")
