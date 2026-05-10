import streamlit as st

st.set_page_config(
    page_title="AI Project Hub",
    layout="wide"
)

st.title("🚀 AI Project Hub")
st.markdown("### Select a project from the sidebar 👈")

st.write("""
This app contains:
- ChatBot 🤖  
- Covid19 Tracker 🦠  
- Death Rates 📉  
- Gold Price Prediction 💰  
- Social Network Ads 📊  
""")

# Optional modern UI tweak
st.markdown("""
<style>
[data-testid="stSidebar"] {
    background-color: #020617;
}
</style>
""", unsafe_allow_html=True)