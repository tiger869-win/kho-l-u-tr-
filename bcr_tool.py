
import streamlit as st
import numpy as np

# Cấu hình giao diện
st.set_page_config(page_title="BCR Master Tool", layout="wide")

st.title("🛡️ BCR Analytics & Roadmap Pro")
st.markdown("---")

# Khởi tạo Session State
if 'history' not in st.session_state:
    st.session_state.history = [] # Lưu kết quả B, P, T
if 'scores' not in st.session_state:
    st.session_state.scores = []  # Lưu số nút (0-9)

# --- PHẦN 1: NHẬP DỮ LIỆU ---
with st.sidebar:
    st.header("🎮 Nhập kết quả")
    res = st.selectbox("Kết quả thắng:", ["Chọn", "Banker (B)", "Player (P)", "Tie (T)"])
    score = st.number_input("Số nút của bên thắng (0-9):", min_value=0, max_value=9, step=1)
    
    if st.button("Cập nhật ván đấu", use_container_width=True):
        if res != "Chọn":
            label = res[0] # Lấy chữ cái đầu B, P, hoặc T
            st.session_state.history.append(label)
            st.session_state.scores.append(score)
            st.toast(f"Đã lưu: {label} - {score} nút")

    if st.button("Xóa dữ liệu cũ"):
        st.session_state.history = []
        st.session_state.scores = []
        st.rerun()

# --- PHẦN 2: PHÂN TÍCH XÁC SUẤT & ĐỒNG CHẤT ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📈 Phân tích xác suất")
    if len(st.session_state.history) > 0:
        hist = st.session_state.history
        total = len(hist)
        
        # Xác suất thực tế (Thống kê mô tả)
        prob_b = (hist.count('B') / total) * 100
        prob_p = (hist.count('P') / total) * 100
        
        st.progress(prob_b / 100, text=f"Banker: {prob_b:.1f}%")
        st.progress(prob_p / 100, text=f"Player: {prob_p:.1f}%")

        # Thuật toán dự đoán dựa trên "Đồng chất nút" (Logic đơn giản hóa)
        # Nếu trung bình nút của 3 ván gần nhất cao (>6), khả năng gãy cầu cao
        if len(st.session_state.scores) >= 3:
            avg_score = sum(st.session_state.scores[-3:]) / 3
            st.write(f"**Trung bình nút gần đây:** {avg_score:.1f}")
            
            if avg_score > 7:
                st.info("💡 Hệ thống: Nút đang 'nặng', xu hướng cầu có thể biến động mạnh.")
            elif avg_score < 3:
                st.info("💡 Hệ thống: Nút đang 'nhẹ', dễ xuất hiện cầu bệt hoặc dây dài.")

with col2:
    st.subheader("🛤️ Chỉ đường (Roadmap Logic)")
    if len(st.session_state.history) >= 4:
        # Logic nhận diện sự tương đồng của các chuỗi (Đồng chất)
        last_4 = "".join(st.session_state.history[-4:])
        
        # Gợi ý dựa trên kinh nghiệm soi cầu
        patterns = {
            "BPBP": "Cầu 1-1 (Zigzag) đang hình thành. Đánh nghịch ván trước.",
            "BBPP": "Cầu 2-2 đang hình thành.",
