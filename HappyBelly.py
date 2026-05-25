import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Happy Belly Resto",
    page_icon="🍣",
    layout="wide"
)

# Custom branding colors via minimalist Markdown styling
st.markdown("""
    <style>
    .brand-title { font-family: 'Serif'; color: #4A3B32; font-size: 42px; font-weight: bold; text-align: center; }
    .brand-subtitle { color: #C5A880; font-size: 14px; tracking: 2px; text-transform: uppercase; text-align: center; font-weight: 600; }
    .promo-box { background-color: #4A3B32; padding: 25px; border-radius: 10px; text-align: center; color: white; border: 2px solid #C5A880; margin-bottom: 25px;}
    .price-tag { color: #C5A880; font-weight: bold; font-size: 18px; }
    </style>
""", unsafe_allow_html=True)

# 2. Hero Header Section
st.markdown('<p class="brand-subtitle">Welcome To</p>', unsafe_allow_html=True)
st.markdown('<p class="brand-title">HAPPY BELLY RESTO</p>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray; font-size: 14px;'>🏆 Ranked No. 2 in Indonesia TOP Sushi Restaurant • 2030 Excellence Awardee</p>", unsafe_allow_html=True)
st.divider()

# 3. Special Promo Banner
st.markdown("""
    <div class="promo-box">
        <p style="color: #C5A880; text-transform: uppercase; letter-spacing: 2px; font-size: 12px; margin: 0;">Chef's Recommendation</p>
        <h2 style="color: white; margin: 5px 0 15px 0; font-size: 32px;">SPECIAL PROMO</h2>
        <span style="font-size: 48px; font-weight: 800; color: #C5A880; display: block;">15% OFF</span>
        <p style="color: #D1D5DB; font-size: 13px; margin: 5px 0 0 0;">Discount applied to all Chef Recommendations below</p>
    </div>
""", unsafe_allow_html=True)

# 4. Chef's Recommendation Items
st.subheader("👨‍🍳 Chef's Recommendations")
col1, col2, col3 = st.columns(3)

with col1:
    st.image("https://images.unsplash.com/photo-1534482421-64566f976cfa?w=500", use_container_width=True)
    st.markdown("**Happy Belly Salmon Sashimi**")
    st.caption("Salmon, Salmon Belly, Aburi Salmon, Aburi Salmon Mentai")
    st.markdown('<span class="price-tag">IDR 250K</span> <span style="text-decoration: line-through; color:gray; font-size:12px;">294K</span>', unsafe_allow_html=True)

with col2:
    st.image("https://images.unsplash.com/photo-1611143669185-af224c5e3252?w=500", use_container_width=True)
    st.markdown("**Tiger Roll**")
    st.caption("Ebi Tempura, Salmon Salad, Tanuki")
    st.markdown('<span class="price-tag">IDR 130K</span> <span style="text-decoration: line-through; color:gray; font-size:12px;">153K</span>', unsafe_allow_html=True)

with col3:
    st.image("https://images.unsplash.com/photo-1553621042-f6e147245754?w=500", use_container_width=True)
    st.markdown("**Double Salmon Cheese Roll**")
    st.caption("Fresh Salmon, Cream Cheese")
    st.markdown('<span class="price-tag">IDR 110K</span> <span style="text-decoration: line-through; color:gray; font-size:12px;">129K</span>', unsafe_allow_html=True)

st.divider()

# 5. Main Course Section
st.markdown('<p class="brand-subtitle">Delicious Bowls & Noodles</p>', unsafe_allow_html=True)
st.header("🍛 Main Courses")

m_col1, m_col2, m_col3 = st.columns(3)

with m_col1:
    with st.container(border=True):
        st.markdown("**Gyu Garlic Fried Rice**")
        st.write("Garlic Fried rice topped with juicy premium steak cuts.")
        st.markdown('<span class="price-tag">120K</span>', unsafe_allow_html=True)

with m_col2:
    with st.container(border=True):
        st.markdown("**Beef Hamburg Don**")
        st.write("Succulent Japanese beef hamburg served with an ONSEN egg.")
        st.markdown('<span class="price-tag">75K</span>', unsafe_allow_html=True)

with m_col3:
    with st.container(border=True):
        st.markdown("**Happy Belly Signature Ramen**")
        st.write("Our classic, rich, and comforting signature ramen bowl.")
        st.markdown('<span class="price-tag">75K</span>', unsafe_allow_html=True)

m_col4, m_col5, _ = st.columns(3)

with m_col4:
    with st.container(border=True):
        st.markdown("**Truffle Bacon Carbonara Ramen**")
        st.write("Creamy Carbonara style Ramen enhanced with premium Truffle oil.")
        st.markdown('<span class="price-tag">110K</span>', unsafe_allow_html=True)

with m_col5:
    with st.container(border=True):
        st.markdown("**Spicy Chicken Ramen**")
        st.write("Ramen served in a fiery, deeply flavorful spicy chicken broth.")
        st.markdown('<span class="price-tag">75K</span>', unsafe_allow_html=True)

st.divider()

# 6. Beverages Section
st.markdown('<p class="brand-subtitle">Cold & Refreshing</p>', unsafe_allow_html=True)
st.header("🍹 Beverages")

b_col1, b_col2, b_col3 = st.columns(3)

with b_col1:
    st.metric(label="Iced Lychee Tea", value="40K", delta="Fresh Lychee Mix", delta_color="off")
    st.metric(label="Iced Lemon Tea", value="40K", delta="Fresh Lemon Mix", delta_color="off")

with b_col2:
    st.metric(label="Ube Milkshake", value="55K", delta="Creamy Ube Flavor", delta_color="off")
    st.metric(label="Matcha Latte", value="55K", delta="Authentic Ube/Matcha", delta_color="off")

with b_col3:
    st.metric(label="Strawberry Soda", value="45K", delta="Muddled Fresh Berries", delta_color="off")
    st.metric(label="Peach Mojito", value="45K", delta="White Rum & Lime blend", delta_color="off")

st.divider()

# 7. Contact / Footer Details
st.subheader("📞 Reservations & Info")
f1, f2, f3 = st.columns(3)

with f1:
    st.info("**Reservations Office**\n\n📍 123 Anywhere St., Any City\n\n📱 1123-456-7890\n\n✉️ hello@reallygreatsite.com")
with f2:
    st.info("**Office Hours**\n\n🗓️ Monday - Friday: 9:00 AM - 6:00 PM\n\n🗓️ Saturday: 9:00 AM - 12:00 PM")
with f3:
    st.info("**Connect With Us**\n\n🔗 Facebook: /HappyBellyResto\n\n📸 Instagram: @HappyBellyResto\n\n*Tag us in your photos!*")
