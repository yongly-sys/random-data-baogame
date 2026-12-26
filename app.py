import streamlit as st
import random
import string
import streamlit.components.v1 as components

# --- KHO DỮ LIỆU MẪU ---
HO = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Huynh", "Phan", "Vu", "Vo", "Dang"]
DEM = ["Van", "Thi", "Quynh", "Cong", "Minh", "Duc", "Ngoc", "Thanh", "Gia", "Bao", "Nhu", "Tuyet"]
TEN = ["Viet", "Phong", "Nhu", "Trang", "Kha", "An", "Binh", "Chi", "Dung", "Giang", "Hieu", "Khanh", "Linh", "Nam"]
DIA_DANH = ["Binh Duong", "Kien Giang", "Lam Dong", "Dak Lak", "Tien Giang", "Ha Noi", "TP.HCM", "Da Nang", "Can Tho", "Hai Phong", "Nghe An", "Thanh Hoa"]

NGAN_HANG = [
    "Vietcombank", "VietinBank", "BIDV", "Agribank", "Techcombank",
    "MB Bank", "ACB", "Sacombank", "VPBank", "SHB",
    "HDBank", "TPBank", "VIB", "Eximbank", "SCB",
    "OCB", "SeABank", "LPBank", "MSB", "Bac A Bank",
    "Nam A Bank", "Kienlongbank", "VietABank", "NCB", "Saigonbank",
    "BVBank", "PVcomBank", "ABBank", "VietBank", "PG Bank",
    "DongA Bank", "OceanBank", "GPBank", "CBBank", "Co-opBank"
]

PHONE_PREFIXES = {
    "Viettel": ["032", "033", "034", "035", "036", "037", "038", "039", "086", "096", "097", "098"],
    "Vinaphone": ["081", "082", "083", "084", "085", "088", "091", "094"],
    "MobiFone": ["070", "076", "077", "078", "079", "089", "090", "093"],
    "Vietnamobile": ["052", "056", "058", "092"],
    "Gmobile": ["059", "099"],
    "Wintel/Itelecom": ["055", "087"]
}

def generate_mixed_string(length):
    chars = string.ascii_letters + string.digits
    while True:
        pwd = ''.join(random.choices(chars, k=length))
        if any(c.isalpha() for c in pwd) and any(c.isdigit() for c in pwd):
            return pwd

def generate_random_data(quantity, stk_length_opt, stk_custom_length, bank, name_style, mk_rut, selected_nets, selected_fields):
    results = []
    for _ in range(quantity):
        if name_style == "2 chữ":
            name = f"{random.choice(HO)} {random.choice(TEN)}"
        elif name_style == "4 chữ":
            name = f"{random.choice(HO)} {random.choice(DEM)} {random.choice(DEM)} {random.choice(TEN)}"
        elif name_style == "5 chữ":
            name = f"{random.choice(HO)} {random.choice(DEM)} {random.choice(DEM)} {random.choice(DEM)} {random.choice(TEN)}"
        else:
            name = f"{random.choice(HO)} {random.choice(DEM)} {random.choice(TEN)}"
        name = name.upper()

        # --- TẠO TÀI KHOẢN ID ---
        # Lấy chữ cuối của tên (ví dụ: VU TUYET PHONG -> PHONG)
        # Chuyển thành chữ thường -> phong
        # Ghép thêm 6 ký tự ngẫu nhiên gồm chữ + số -> phongrc73d2
        last_name = name.split()[-1].lower()
        account_id = f"{last_name}{generate_mixed_string(6)}"

        if stk_length_opt == "Số Tùy Chọn":
            length = stk_custom_length
        else:
            length = int(stk_length_opt.split()[0])
        stk = "".join(random.choices(string.digits, k=length))

        location = random.choice(DIA_DANH)
        random_str1 = generate_mixed_string(random.randint(8, 12))  # Dùng cho Email
        random_str2 = generate_mixed_string(random.randint(8, 10))  # Mật khẩu 2

        if not selected_nets:
            phone = "Chưa_Chọn_Mạng"
        else:
            chosen_net = random.choice(selected_nets)
            prefix = random.choice(PHONE_PREFIXES[chosen_net])
            phone = prefix + "".join(random.choices(string.digits, k=7))

        email = f"{random_str1}{random.randint(100, 9999)}@gmail.com"
        year = random.randint(1980, 2005)
        month = random.randint(1, 12)
        day = random.randint(1, 28)
        dob = f"{year}/{month:02d}/{day:02d}"

        record_parts = []
        if selected_fields.get("Tên"): record_parts.append(name)
        if selected_fields.get("Số TK"): record_parts.append(stk)
        if selected_fields.get("Ngân hàng"): record_parts.append(bank)
        if selected_fields.get("Địa danh"): record_parts.append(location)
        if selected_fields.get("Tài Khoản ID"): record_parts.append(account_id)
        if selected_fields.get("Mật khẩu 2"): record_parts.append(random_str2)
        if selected_fields.get("MK Rút"): record_parts.append(mk_rut if mk_rut else "Chưa_Nhập")
        if selected_fields.get("SĐT"): record_parts.append(phone)
        if selected_fields.get("Email"): record_parts.append(email)
        if selected_fields.get("Ngày sinh"): record_parts.append(dob)

        record = "|".join(record_parts)
        results.append(record)
    return results

# --- GIAO DIỆN STREAMLIT ---
st.set_page_config(page_title="Random Account Generator", layout="wide")

# CSS TÙY CHỈNH GIAO DIỆN
st.markdown("""
<style>
    /* Nền và chữ tổng thể */
    .stApp { background-color: #1e293b; color: white; }
    
    /* Tiêu đề chính */
    .title-text { 
        color: #ffffff; font-size: 42px; font-weight: bold; 
        text-shadow: 0 0 15px #00ffff; margin-bottom: 30px; 
    }
    
    /* Làm to và đẹp tiêu đề các phần */
    .section-header { 
        font-size: 20px; font-weight: bold; color: #38bdf8; 
        margin-top: 15px; margin-bottom: 10px; 
        border-left: 5px solid #38bdf8; padding-left: 10px;
    }
    
    /* Chỉnh lại nhãn của các ô nhập liệu cho to rõ hơn */
    .stSelectbox label, .stNumberInput label, .stTextInput label { 
        font-size: 15px !important; font-weight: 600 !important; color: #cbd5e1 !important; 
    }
    
    /* Hộp kết quả */
    .output-box { 
        background-color: #334155; padding: 12px; border-radius: 8px; 
        margin-bottom: 8px; font-family: 'Courier New', Courier, monospace; 
        color: #e2e8f0; border-left: 4px solid #0ea5e9; font-size: 15px;
    }
    
    /* Nút Tạo Data */
    .stButton>button {
        background-color: #0ea5e9; color: white; font-weight: bold; font-size: 18px;
        border: none; padding: 15px; border-radius: 8px; transition: 0.3s;
    }
    .stButton>button:hover { background-color: #0284c7; color: white; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title-text">🔥 RANDOM ACCOUNT GENERATOR ULTRA</div>', unsafe_allow_html=True)

# HÀNG 1: THU GỌN TẤT CẢ VÀO 1 HÀNG NGANG (5 CỘT)
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    quantity = st.number_input("Số lượng", min_value=1, max_value=1000, value=5)
with col2:
    stk_length_options = ["9 số", "10 số", "11 số", "12 số", "13 số", "14 số", "Số Tùy Chọn"]
    stk_length_selected = st.selectbox("Độ dài STK", stk_length_options)
with col3:
    bank = st.selectbox("Ngân hàng", NGAN_HANG)
with col4:
    name_style = st.selectbox("Kiểu tên", ["2 chữ", "3 chữ", "4 chữ", "5 chữ"])
with col5:
    mk_rut = st.text_input("MK Rút (Mã PIN)", value="", placeholder="Nhập PIN...")

# Xử lý ô nhập STK tùy chọn (Nếu có chọn)
if stk_length_selected == "Số Tùy Chọn":
    stk_custom_length = st.number_input("Nhập số lượng số cho STK (Tùy chọn):", min_value=1, max_value=20, value=15)
else:
    stk_custom_length = 0 

st.write("") # Khoảng trống nhỏ

# HÀNG 2: CHỌN NHÀ MẠNG (CHỮ TO HƠN)
st.markdown('<div class="section-header">📶 Chọn Nhà mạng SĐT (Có thể chọn nhiều mạng)</div>', unsafe_allow_html=True)
phone_nets = list(PHONE_PREFIXES.keys())
net_cols = st.columns(len(phone_nets))
selected_nets = []
for i, net in enumerate(phone_nets):
    with net_cols[i]:
        if st.checkbox(net, value=True, key=f"net_{net}"):
            selected_nets.append(net)

st.write("") # Khoảng trống nhỏ

# HÀNG 3: CHỌN TRƯỜNG DỮ LIỆU (CHỮ TO HƠN)
st.markdown('<div class="section-header">📝 Chọn trường dữ liệu muốn xuất</div>', unsafe_allow_html=True)
fields = ["Tên", "Số TK", "Ngân hàng", "Địa danh", "Tài Khoản ID", "Mật khẩu 2", "MK Rút", "SĐT", "Email", "Ngày sinh"]
selected_fields = {}
check_cols = st.columns(5)
for i, field in enumerate(fields):
    with check_cols[i % 5]:
        selected_fields[field] = st.checkbox(field, value=True)

st.write("") 

# NÚT TẠO DATA
generate_btn = st.button("🪄 TẠO DATA", use_container_width=True)

st.write("---")

# XỬ LÝ VÀ HIỂN THỊ KẾT QUẢ
if generate_btn:
    st.session_state.generated_data = generate_random_data(
        quantity, stk_length_selected, stk_custom_length, bank, name_style, mk_rut, selected_nets, selected_fields
    )
    
if 'generated_data' in st.session_state:
    all_text = "\n".join(st.session_state.generated_data)
    
    # KHU VỰC COPY
    st.markdown('<div class="section-header">📋 Sao chép dữ liệu</div>', unsafe_allow_html=True)
    
    copy_html = f"""
    <textarea id="data-to-copy" style="display:none;">{all_text}</textarea>
    <button onclick="copyToClipboard()" style="background-color: #22c55e; color: white; padding: 12px 20px; border: none; border-radius: 8px; cursor: pointer; font-weight: bold; font-size: 16px; width: 100%; transition: 0.3s;">
        📋 COPY ALL (Bấm để Copy toàn bộ)
    </button>
    <script>
    function copyToClipboard() {{
        var text = document.getElementById("data-to-copy").value;
        navigator.clipboard.writeText(text).then(function() {{
            alert('✅ Đã copy toàn bộ dữ liệu!');
        }}, function(err) {{
            alert('❌ Lỗi copy, hãy copy thủ công ở ô bên dưới.');
        }});
    }}
    </script>
    """
    components.html(copy_html, height=60)
    
    st.text_area("Hoặc copy thủ công (Ctrl+A -> Ctrl+C):", value=all_text, height=100)
    
    st.write("---")
    
    # DANH SÁCH CHI TIẾT
    st.markdown('<div class="section-header">📄 Danh sách chi tiết</div>', unsafe_allow_html=True)
    for item in st.session_state.generated_data:
        st.markdown(f'<div class="output-box">{item}</div>', unsafe_allow_html=True)