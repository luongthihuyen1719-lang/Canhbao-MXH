import streamlit as st
import plotly.express as px

# =============================
# CẤU HÌNH TRANG
# =============================
st.set_page_config(
    page_title=" Cảnh Báo Thời Gian Sử Dụng Mạng Xã Hội ",
    page_icon="📱",
    layout="wide"
)

# =============================
# CSS GIAO DIỆN 
# =============================
st.markdown("""
<style>
.hero {
    padding: 40px;
    border-radius: 20px;
    background: linear-gradient(135deg, #141E30, #243B55);
    text-align: center;
    color: white;
    font-size: 32px;
    font-weight: bold;
}

.card {
    padding: 25px;
    border-radius: 15px;
    background-color: #1c1f26;
    color: white;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.4);
}

.result-box {
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
}

.stButton>button {
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    color: white;
    font-size: 18px;
    border-radius: 10px;
    padding: 10px 25px;
}
</style>
""", unsafe_allow_html=True)

# =============================
# HEADER
# =============================
st.markdown('<div class="hero">📱 Cảnh Báo Thời Gian Sử Dụng Mạng Xã Hội</div>', unsafe_allow_html=True)
st.write("")

col1, col2 = st.columns([1,1])

# =============================
# NHẬP DỮ LIỆU
# =============================
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Nhập thông tin của bạn")

    gio = st.text_input("⏳ Nhập số giờ sử dụng mỗi ngày")
    so_app = st.text_input("📲 Nhập số ứng dụng mạng xã hội đang dùng")

    analyze = st.button("🔍 Phân tích mức độ")

    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📈 Thông tin bạn đã nhập")

    if gio:
        st.metric("Giờ/ngày", gio)
    if so_app:
        st.metric("Số ứng dụng", so_app)

    st.markdown('</div>', unsafe_allow_html=True)

# =============================
# PHÂN TÍCH
# =============================
if analyze:

    if gio == "" or so_app == "":
        st.error("⚠ Vui lòng nhập đầy đủ thông tin!")
    else:
        try:
            gio = float(gio)
            so_app = int(so_app)

            if gio < 0 or gio > 24 or so_app < 0:
                st.error("⚠ Dữ liệu không hợp lệ!")
            else:
                st.divider()

                # TÍNH ĐIỂM RỦI RO
                risk_score = gio * 10 + so_app * 3
                risk_percent = min(int(risk_score), 100)

                # =============================
                # PHÂN LOẠI THEO SỐ GIỜ
                # =============================
                if gio <= 2:
                    muc_do = "MỨC 1 - SỬ DỤNG LÀNH MẠNH"
                    color = "#28a745"
                    advice = [
                        "👍 Duy trì thói quen sử dụng hợp lý.",
                        "📚 Ưu tiên thời gian cho học tập và vận động.",
                        "🌙 Hạn chế dùng điện thoại trước khi ngủ."
                    ]

                elif 2 < gio <= 4:
                    muc_do = "MỨC 2 - SỬ DỤNG TRUNG BÌNH"
                    color = "#17a2b8"
                    advice = [
                        "⏳ Cân đối thời gian giữa học và giải trí.",
                        "🔕 Tắt thông báo không cần thiết.",
                        "📅 Lập thời gian biểu sử dụng mạng xã hội."
                    ]

                elif 4 < gio <= 6:
                    muc_do = "MỨC 3 - NGUY CƠ CAO"
                    color = "#ffc107"
                    advice = [
                        "⚠ Giảm thời gian xuống dưới 4 giờ/ngày.",
                        "📵 Không sử dụng điện thoại trong giờ học.",
                        "🏃 Tăng hoạt động thể thao và giao tiếp trực tiếp."
                    ]

                else:
                    muc_do = "MỨC 4 - CẢNH BÁO NGHIÊM TRỌNG"
                    color = "#dc3545"
                    advice = [
                        "🚨 Cần giảm ngay thời gian sử dụng.",
                        "📱 Gỡ bớt ứng dụng không cần thiết.",
                        "👨‍👩‍👧 Trao đổi với gia đình/thầy cô để điều chỉnh.",
                        "🧠 Tránh lệ thuộc mạng xã hội gây ảnh hưởng tâm lý."
                    ]

                # =============================
                # HIỂN THỊ MỨC ĐỘ
                # =============================
                st.markdown(
                    f'<div class="result-box" style="background-color:{color};color:white;">'
                    f'{muc_do}'
                    '</div>',
                    unsafe_allow_html=True
                )

                # =============================
                # HIỂN THỊ RỦI RO %
                # =============================
                st.subheader("📊 Mức độ rủi ro")

                st.progress(risk_percent / 100)

                st.markdown(
                    f"""
                    <div style="
                        text-align:center;
                        font-size:28px;
                        font-weight:bold;
                        color:#00c6ff;">
                        {risk_percent}%
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # Phân loại theo %
                if risk_percent < 30:
                    st.success("🟢 Rủi ro thấp")
                elif 30 <= risk_percent < 60:
                    st.info("🔵 Rủi ro trung bình")
                elif 60 <= risk_percent < 80:
                    st.warning("🟡 Rủi ro cao")
                else:
                    st.error("🔴 Rủi ro rất cao - Cần điều chỉnh ngay!")

                # =============================
                # BIỂU ĐỒ
                # =============================
                chart_data = {
                    "Chỉ số": ["Số giờ", "Số ứng dụng"],
                    "Giá trị": [gio, so_app]
                }

                fig = px.bar(
                    chart_data,
                    x="Chỉ số",
                    y="Giá trị",
                    text="Giá trị",
                    template="plotly_dark"
                )

                st.plotly_chart(fig, use_container_width=True)

                # =============================
                # LỜI KHUYÊN
                # =============================
                st.subheader("💡 Lời khuyên dành cho bạn")

                for item in advice:
                    st.write("•", item)

        except:
            st.error("⚠ Vui lòng nhập số hợp lệ!")

# =============================
# FOOTER
# =============================
st.caption("© 2026 NHÓM 2 - LỚP 10A2 - TRƯỜNG THPT ĐÌNH LẬP")
