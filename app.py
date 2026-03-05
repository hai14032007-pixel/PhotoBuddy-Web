import streamlit as st
import google.generativeai as genai

# Cài đặt giao diện trang web
st.set_page_config(page_title="PhotoBuddy", page_icon="📸", layout="wide")
st.title("📸 PhotoBuddy - Trợ lý Nhiếp ảnh AI của bạn")
st.markdown("Nhập môi trường bạn muốn chụp (VD: Chụp chân dung ban đêm ở phố đi bộ), PhotoBuddy sẽ gợi ý thông số!")

# --- THANH BÊN (SIDEBAR) ---
st.sidebar.header("⚙️ Cài đặt hệ thống")
api_key = st.sidebar.text_input("Nhập Gemini API Key của bạn vào đây:", type="password")

st.sidebar.markdown("---")
st.sidebar.subheader("🎛️ Bảng giả lập thông số (Minh họa)")
st.sidebar.slider("ISO", min_value=100, max_value=6400, value=400, step=100)
st.sidebar.slider("Khẩu độ (f/)", min_value=1.4, max_value=22.0, value=2.8, step=0.1)
st.sidebar.slider("Tốc độ màn trập (1/s)", min_value=1, max_value=4000, value=100, step=10)

# --- LOGIC CHAT VỚI AI ---
if api_key:
    genai.configure(api_key=api_key)
    # Cài đặt "Nhân vật" cho AI
    model = genai.GenerativeModel('gemini-1.5-flash',
        system_instruction="Bạn là PhotoBuddy, một chuyên gia nhiếp ảnh tận tâm. Nhiệm vụ của bạn là hướng dẫn người mới bắt đầu cách chỉnh ISO, Khẩu độ, Tốc độ màn trập và gợi ý bố cục chụp dựa trên môi trường sáng mà họ cung cấp. Trả lời ngắn gọn, dễ hiểu, trình bày rõ ràng từng thông số."
    )

    # Lưu trữ lịch sử chat
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Hiển thị tin nhắn cũ
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Khung nhập tin nhắn
    if prompt := st.chat_input("Bạn đang muốn chụp gì ở đâu?"):
        # Hiển thị câu hỏi của người dùng
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # AI xử lý và trả lời
        with st.chat_message("assistant"):
            with st.spinner("PhotoBuddy đang tính toán thông số ánh sáng..."):
                response = model.generate_content(prompt)
                st.markdown(response.text)
        # Lưu câu trả lời của AI
        st.session_state.messages.append({"role": "assistant", "content": response.text})
else:
    st.warning("⚠️ Vui lòng nhập API Key ở menu bên trái để bắt đầu sử dụng PhotoBuddy!")