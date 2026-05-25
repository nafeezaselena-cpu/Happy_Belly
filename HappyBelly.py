import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Happy Belly Resto - Order System",
    page_icon="🍣",
    layout="wide"
)

# Custom branding & layout styling via Markdown
st.markdown("""
    <style>
    .brand-title { font-family: 'Serif'; color: #4A3B32; font-size: 42px; font-weight: bold; text-align: center; }
    .brand-subtitle { color: #C5A880; font-size: 14px; tracking: 2px; text-transform: uppercase; text-align: center; font-weight: 600; }
    .promo-box { background-color: #4A3B32; padding: 25px; border-radius: 10px; text-align: center; color: white; border: 2px solid #C5A880; margin-bottom: 25px;}
    .price-tag { color: #C5A880; font-weight: bold; font-size: 18px; }
    .bill-box { background-color: #FDFBF7; padding: 20px; border-radius: 8px; border: 1px solid #E5E7EB; }
    </style>
""", unsafe_allow_html=True)

# Inisialisasi dictionary untuk menampung jumlah pesanan (Kalkulator otomatis)
if 'cart' not in st.session_state:
    st.session_state.cart = {}

# Daftar Menu, Harga asli, dan Status Promo (True/False)
menu_items = {
    # Chef's Recommendations (Diskon 15%)
    "Happy Belly Salmon Sashimi": {"price": 250, "promo": True, "category": "recom"},
    "Tiger Roll": {"price": 130, "promo": True, "category": "recom"},
    "Double Salmon Cheese Roll": {"price": 110, "promo": True, "category": "recom"},
    # Main Courses
    "Gyu Garlic Fried Rice": {"price": 120, "promo": False, "category": "main"},
    "Beef Hamburg Don": {"price": 75, "promo": False, "category": "main"},
    "Happy Belly Signature Ramen": {"price": 75, "promo": False, "category": "main"},
    "Truffle Bacon Carbonara Ramen": {"price": 110, "promo": False, "category": "main"},
    "Spicy Chicken Ramen": {"price": 75, "promo": False, "category": "main"},
    # Beverages
    "Iced Lychee Tea": {"price": 40, "promo": False, "category": "drink"},
    "Iced Lemon Tea": {"price": 40, "promo": False, "category": "drink"},
    "Ube Milkshake": {"price": 55, "promo": False, "category": "drink"},
    "Matcha Latte": {"price": 55, "promo": False, "category": "drink"},
    "Strawberry Soda": {"price": 45, "promo": False, "category": "drink"},
    "Peach Mojito": {"price": 45, "promo": False, "category": "drink"}
}

# Fungsi pembantu untuk update jumlah item di keranjang
def update_cart(item_name, qty):
    st.session_state.cart[item_name] = qty

# --- TAMPILAN UTAMA RESTORAN ---
st.markdown('<p class="brand-subtitle">Welcome To</p>', unsafe_allow_html=True)
st.markdown('<p class="brand-title">HAPPY BELLY RESTO</p>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray; font-size: 14px;'>🏆 Ranked No. 2 in Indonesia TOP Sushi Restaurant • 2030 Excellence Awardee</p>", unsafe_allow_html=True)
st.divider()

# Layout utama: Membagi Menu (Kiri) dan Kasir/Kalkulator (Kanan)
col_menu, col_cart = st.columns([2, 1])

with col_menu:
    # Promo Banner
    st.markdown("""
        <div class="promo-box">
            <p style="color: #C5A880; text-transform: uppercase; letter-spacing: 2px; font-size: 12px; margin: 0;">Chef's Recommendation</p>
            <h2 style="color: white; margin: 5px 0 15px 0; font-size: 32px;">SPECIAL PROMO</h2>
            <span style="font-size: 48px; font-weight: 800; color: #C5A880; display: block;">15% OFF</span>
            <p style="color: #D1D5DB; font-size: 13px; margin: 5px 0 0 0;">Discount applied to all Chef Recommendations below</p>
        </div>
    """, unsafe_allow_html=True)

    # 1. Section Chef's Recommendations
    st.subheader("👨‍🍳 Chef's Recommendations (Diskon 15%)")
    ch1, ch2, ch3 = st.columns(3)
    
    with ch1:
        st.image("https://images.unsplash.com/photo-1534482421-64566f976cfa?w=500", use_container_width=True)
        st.markdown("**Happy Belly Salmon Sashimi**")
        st.markdown('<span class="price-tag">IDR 212.5K</span> <span style="text-decoration: line-through; color:gray; font-size:12px;">250K</span>', unsafe_allow_html=True)
        q1 = st.number_input("Jumlah Pesan", min_value=0, max_value=20, step=1, key="q_sashimi", on_change=lambda: update_cart("Happy Belly Salmon Sashimi", st.session_state.q_sashimi))

    with ch2:
        st.image("https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=500", use_container_width=True)
        st.markdown("**Tiger Roll**")
        st.markdown('<span class="price-tag">IDR 110.5K</span> <span style="text-decoration: line-through; color:gray; font-size:12px;">130K</span>', unsafe_allow_html=True)
        q2 = st.number_input("Jumlah Pesan", min_value=0, max_value=20, step=1, key="q_tiger", on_change=lambda: update_cart("Tiger Roll", st.session_state.q_tiger))

    with ch3:
        st.image("https://images.unsplash.com/photo-1553621042-f6e147245754?w=500", use_container_width=True)
        st.markdown("**Double Salmon Cheese Roll**")
        st.markdown('<span class="price-tag">IDR 93.5K</span> <span style="text-decoration: line-through; color:gray; font-size:12px;">110K</span>', unsafe_allow_html=True)
        q3 = st.number_input("Jumlah Pesan", min_value=0, max_value=20, step=1, key="q_double", on_change=lambda: update_cart("Double Salmon Cheese Roll", st.session_state.q_double))

    st.divider()

    # 2. Section Main Courses
    st.header("🍛 Main Courses")
    m_col1, m_col2, m_col3 = st.columns(3)
    
    with m_col1:
        with st.container(border=True):
            st.markdown("**Gyu Garlic Fried Rice**\n\nGarlic Fried rice with steak topping.")
            st.markdown('<span class="price-tag">120K</span>', unsafe_allow_html=True)
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_gyu", on_change=lambda: update_cart("Gyu Garlic Fried Rice", st.session_state.q_gyu))

    with m_col2:
        with st.container(border=True):
            st.markdown("**Beef Hamburg Don**\n\nHamburg Don with ONSEN egg.")
            st.markdown('<span class="price-tag">75K</span>', unsafe_allow_html=True)
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_hamburg", on_change=lambda: update_cart("Beef Hamburg Don", st.session_state.q_hamburg))

    with m_col3:
        with st.container(border=True):
            st.markdown("**Happy Belly Signature Ramen**\n\nOur original signature rich ramen.")
            st.markdown('<span class="price-tag">75K</span>', unsafe_allow_html=True)
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_sig_ramen", on_change=lambda: update_cart("Happy Belly Signature Ramen", st.session_state.q_sig_ramen))

    m_col4, m_col5, _ = st.columns(3)
    with m_col4:
        with st.container(border=True):
            st.markdown("**Truffle Bacon Carbonara Ramen**\n\nCreamy carbonara style ramen.")
            st.markdown('<span class="price-tag">110K</span>', unsafe_allow_html=True)
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_truffle_ramen", on_change=lambda: update_cart("Truffle Bacon Carbonara Ramen", st.session_state.q_truffle_ramen))

    with m_col5:
        with st.container(border=True):
            st.markdown("**Spicy Chicken Ramen**\n\nRamen with spicy chicken broth.")
            st.markdown('<span class="price-tag">75K</span>', unsafe_allow_html=True)
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_spicy_ramen", on_change=lambda: update_cart("Spicy Chicken Ramen", st.session_state.q_spicy_ramen))

    st.divider()

    # 3. Section Beverages
    st.header("🍹 Beverages")
    b_col1, b_col2, b_col3 = st.columns(3)
    
    with b_col1:
        with st.container(border=True):
            st.markdown("**Iced Lychee Tea** (40K)")
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_lychee", on_change=lambda: update_cart("Iced Lychee Tea", st.session_state.q_lychee))
        with st.container(border=True):
            st.markdown("**Iced Lemon Tea** (40K)")
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_lemon", on_change=lambda: update_cart("Iced Lemon Tea", st.session_state.q_lemon))

    with b_col2:
        with st.container(border=True):
            st.markdown("**Ube Milkshake** (55K)")
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_ube", on_change=lambda: update_cart("Ube Milkshake", st.session_state.q_ube))
        with st.container(border=True):
            st.markdown("**Matcha Latte** (55K)")
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_matcha", on_change=lambda: update_cart("Matcha Latte", st.session_state.q_matcha))

    with b_col3:
        with st.container(border=True):
            st.markdown("**Strawberry Soda** (45K)")
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_strawberry", on_change=lambda: update_cart("Strawberry Soda", st.session_state.q_strawberry))
        with st.container(border=True):
            st.markdown("**Peach Mojito** (45K)")
            st.number_input("Jumlah", min_value=0, max_value=20, key="q_peach", on_change=lambda: update_cart("Peach Mojito", st.session_state.q_peach))


# --- PANEL KALKULATOR & FORM PEMESANAN (KANAN) ---
with col_cart:
    st.subheader("🛒 Kalkulator Pesanan")
    
    # Form Data Pelanggan
    cust_name = st.text_input("Nama Pelanggan:", placeholder="Masukkan nama Anda")
    table_num = st.text_input("Nomor Meja / Alamat:", placeholder="Contoh: Meja 05 / Takeaway")
    notes = st.text_area("Catatan Tambahan:", placeholder="Contoh: ramen tidak pakai daun bawang")

    st.markdown("### Rincian Tagihan")
    
    total_bill = 0.0
    order_summary_text = ""
    has_items = False
    
    # Penghitungan Otomatis secara Real-Time
    st.markdown('<div class="bill-box">', unsafe_allow_html=True)
    
    for item, qty in list(st.session_state.cart.items()):
        if qty > 0:
            has_items = True
            base_price = menu_items[item]["price"]
            # Hitung diskon jika item termasuk kategori promo
            final_price = base_price * 0.85 if menu_items[item]["promo"] else base_price
            item_total = final_price * qty
            total_bill += item_total
            
            # Teks rincian untuk struk aplikasi
            promo_label = " (Promo 15% OFF)" if menu_items[item]["promo"] else ""
            st.write(f"**{qty}x** {item}{promo_label}")
            st.write(f"👉 {qty} x {final_price}K = **IDR {item_total:.1f}K**")
            st.markdown("---")
            
            # Format teks untuk dikirimkan ke WhatsApp Restoran
            order_summary_text += f"- {qty}x {item} (@{final_price}k) = {item_total}k\n"
            
    if not has_items:
        st.info("Belum ada menu yang dipilih. Naikkan jumlah pesanan pada menu di samping kiri!")
    else:
        st.markdown(f"### **Total Bayar: IDR {total_bill:.1f}K**")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Tombol Kirim Pesanan via WhatsApp
    if has_items:
        if st.button("🚀 Kirim Pesanan ke Kasir (WhatsApp)", type="primary"):
            if not cust_name or not table_num:
                st.error("Silakan isi Nama dan Nomor Meja terlebih dahulu sebelum memesan!")
            else:
                # Ganti dengan nomor WhatsApp Restoran Anda (gunakan kode negara tanpa spasi/tanda +)
                whatsapp_number = "6281234567890" 
                
                # Format template text pesan WA
                wa_message = (
                    f"Halo%20Happy%20Belly%20Resto%21%20Saya%20ingin%20memesan%3A%0A%0A"
                    f"*Detail%20Pelanggan*%3A%0A"
                    f"Nama%3A%20{cust_name}%0A"
                    f"Meja%2FAlamat%3A%20{table_num}%0A"
                    f"Catatan%3A%20{notes if notes else '-'}%0A%0A"
                    f"*Daftar%20Pesanan*%3A%0A{order_summary_text.replace(' ', '%20').replace('\n', '%0A')}%0A"
                    f"*Total%20Akhir*%3A%20*IDR%20{total_bill:.1f}K*"
                )
                
                # Buat tautan URL otomatis
                wa_link = f"https://wa.me/{whatsapp_number}?text={wa_message}"
                
                st.success("Pesanan berhasil dikalkulasi!")
                # Tautan link eksternal langsung ke chat WA kasir
                st.markdown(f'<a href="{wa_link}" target="_blank" style="background-color:#25D366;color:white;padding:12px 20px;text-decoration:none;border-radius:5px;font-weight:bold;display:inline-block;text-align:center;width:100%;">💬 Buka WhatsApp & Kirim Sekarang</a>', unsafe_allow_html=True)

st.divider()

# Footer Informasi Kontak Resmi
st.subheader("📞 Reservations & Info")
f1, f2, f3 = st.columns(3)

with f1:
    st.info("**Reservations Office**\n\n📍 123 Anywhere St., Any City\n\n📱 1123-456-7890\n\n✉️ hello@reallygreatsite.com")
with f2:
    st.info("**Office Hours**\n\n🗓️ Monday - Friday: 9:00 AM - 6:00 PM\n\n🗓️ Saturday: 9:00 AM - 12:00 PM")
with f3:
    st.info("**Connect With Us**\n\n🔗 Facebook: /HappyBellyResto\n\n📸 Instagram: @HappyBellyResto\n\n*Tag us in your photos!*")
