import streamlit as st
from engine import PersonalizationEngine

st.set_page_config(page_title="Troopod AI PM | Ad-to-LP", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f8fafc; }
    .stButton>button { background-color: #020617; color: white; border-radius: 10px; width: 100%; }
    .enhanced-box { 
        padding: 40px; border-radius: 20px; border: 3px solid #10b981; 
        background-color: white; text-align: center; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎯 Troopod AI: Ad-to-LP Personalizer")
st.write("Applying CRO principles to enhance existing landing pages via Groq LPU.")

if "engine" not in st.session_state:
    st.session_state.engine = PersonalizationEngine()

col1, col2 = st.columns(2)
with col1:
    ad_image = st.file_uploader("1. Upload Ad Creative", type=['png', 'jpg', 'jpeg'])
with col2:
    lp_url = st.text_input("2. Target Landing Page URL", placeholder="https://example.com")

if st.button("🚀 Run Personalization Flow") and ad_image and lp_url:
    with st.spinner("Analyzing Ad Intent & Page Context..."):
        site_info = st.session_state.engine.scrape_website(lp_url)
        
        # PM Fix: Handle blocked scrapers gracefully
        if "error" in site_info:
            st.warning("⚠️ Website is protected. AI is personalizing based on Ad Creative intent.")
        
        result = st.session_state.engine.generate_optimized_content(ad_image, site_info)
        
        st.divider()
        res_col1, res_col2 = st.columns([1, 1.5])
        
        with res_col1:
            st.subheader("🖼️ Source Ad")
            st.image(ad_image, use_container_width=True)
            st.info(f"**Existing Heading:** {result['original_h1']}")

        with res_col2:
            st.subheader("✨ Enhanced Hero Section")
            st.markdown(f"""
                <div class="enhanced-box">
                    <h1 style="font-size: 2.8em; color: #0f172a;">{result['enhanced_headline']}</h1>
                    <p style="font-size: 1.1em; color: #475569;">{result['enhanced_subtext']}</p>
                    <br>
                    <button style="padding: 12px 40px; background-color: #10b981; color: white; border: none; border-radius: 8px;">
                        {result['enhanced_cta']}
                    </button>
                </div>
            """, unsafe_allow_html=True)
            
            with st.expander("📝 AI PM Strategy (CRO Logic)"):
                st.write(result['cro_logic'])