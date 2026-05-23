import requests
import streamlit as st

# 🎨 1. إعدادات الصفحة والتصميم (CSS Injection)
st.set_page_config(page_title="Professional URL Scanner", page_icon="🛡️", layout="centered")

# إضافة تصميم مخصص لتوسيط العناوين وإضافة الفوتر في الأسفل
st.markdown("""
    <style>
    /* توسيط العنوان الرئيسي */
    .main-title {
        text-align: center;
        color: #1E88E5;
        font-size: 50px;
        font-weight: bold;
        margin-bottom: 0px;
    }
    /* تنسيق الفوتر */
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #f1f1f1;
        color: #333;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        border-top: 1px solid #e1e1e1;
    }
    </style>
    """, unsafe_allow_html=True)

# عرض العنوان المنسق
st.markdown('<p class="main-title">🛡️ Smart Network Scanner</p>', unsafe_allow_html=True)
st.write("<p style='text-align: center; color: gray;'>Professional Security Automation Tool</p>", unsafe_allow_html=True)

st.divider() # خط فاصل للمظهر المرتب

# 📦 2. منطقة المدخلات بشكل مرتب
with st.container():
    url_input = st.text_input("🔗 Target Website Domain:", "fortinet.com")
    security_level = st.selectbox("🛡️ Security Level:", ["High", "Medium", "Low"])

# 🔘 3. زر التشغيل والنتائج
if st.button("🚀 Start Professional Scan"):
    with st.spinner("Analyzing Network..."):
        # تنظيف الرابط (Bypass Cloudflare checks by domain only)
        domain = url_input.replace("https://", "").replace("http://", "").replace("www.", "").split("/")[0]
        api_endpoint = f"http://ip-api.com/json/{domain}"
        
        try:
            response = requests.get(api_endpoint)
            data = response.json()
            
            if data.get("status") == "success":
                st.success(f"✅ Analysis for {domain} completed!")
                
                # عرض النتائج في أعمدة (Columns) ليكون الشكل مرتباً جداً
                c1, c2 = st.columns(2)
                with c1:
                    st.info(f"**🌐 Server IP:**\n{data.get('query')}")
                    st.info(f"**🌍 Country:**\n{data.get('country')}")
                with c2:
                    st.info(f"**🏢 ISP / Provider:**\n{data.get('isp')}")
                    st.info(f"**📍 City:**\n{data.get('city')}")
            else:
                st.error("Invalid Domain or Server Error.")
        except:
            st.error("Connection Error.")

# 🏷️ 4. إضافة الفوتر باسمك
footer_html = """
<div class="footer">
    <p>Developed with ❤️ by <b>Saifeddin Qatma</b> | Automation Expert</p>
</div>
"""
st.markdown(footer_html, unsafe_allow_html=True)
