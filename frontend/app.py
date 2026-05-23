import streamlit as st
import requests
import json
import os

API_URL = os.environ.get("API_URL", "http://backend:8000/api/v1/analyze")

# Page configuration
st.set_page_config(page_title="GenAI Triage Gateway", page_icon="🤖", layout="centered")

# Custom CSS for styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');

/* Apply font to elements */
html, body, [class*="css"], .stMarkdown {
    font-family: 'Outfit', sans-serif;
}

/* Gradient Title */
.gradient-title {
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #FF3366 0%, #FF9933 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
    text-align: center;
}

.subtitle {
    font-size: 1.1rem;
    color: #888888;
    text-align: center;
    margin-bottom: 25px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="gradient-title">🤖 GenAI Triage & Action Gateway</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Intelligent pre-processor to categorize, analyze sentiment, and route customer tickets.</div>', unsafe_allow_html=True)

# Sidebar configuration
st.sidebar.image("https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?auto=format&fit=crop&w=400&h=150&q=80", use_container_width=True)
st.sidebar.title("🔑 Configuration")
groq_api_key = st.sidebar.text_input(
    "Groq API Key",
    type="password",
    placeholder="gsk_...",
    help="Enter your Groq API Key. Get one at console.groq.com."
)

st.sidebar.markdown("""
---
### How to use:
1. Get a free API Key from the [Groq Console](https://console.groq.com/).
2. Paste it in the input box above.
3. Enter the customer ticket/email.
4. Click **Analyze Message**.
""")

raw_text = st.text_area(
    "Enter customer email or ticket here:",
    height=180,
    placeholder="e.g., My account was charged twice this month. Please refund the extra charge immediately!"
)

if st.button("Analyze Message", type="primary", use_container_width=True):
    if not raw_text.strip():
        st.warning("Please enter some text to analyze.")
    else:
        with st.spinner("Analyzing message with Llama-3.1 on Groq..."):
            try:
                payload = {"raw_text": raw_text}
                if groq_api_key.strip():
                    payload["groq_api_key"] = groq_api_key.strip()
                
                response = requests.post(API_URL, json=payload)
                
                if response.status_code == 200:
                    data = response.json()
                    st.success("Analysis Complete!")
                    
                    # Beautiful Cards
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.markdown(
                            f"""
                            <div style="background: rgba(255,255,255,0.05); border-left: 5px solid #FF3366; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                                <p style="margin: 0; font-size: 0.8rem; color: #888; text-transform: uppercase;">Category</p>
                                <p style="margin: 0; font-size: 1.25rem; font-weight: 600;">{data.get("category", "N/A").title()}</p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                    with col2:
                        sentiment = data.get("sentiment", "neutral").lower()
                        sentiment_color = "#33FF66" if sentiment == "positive" else ("#FF3333" if sentiment == "negative" else "#FFFF33")
                        st.markdown(
                            f"""
                            <div style="background: rgba(255,255,255,0.05); border-left: 5px solid {sentiment_color}; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                                <p style="margin: 0; font-size: 0.8rem; color: #888; text-transform: uppercase;">Sentiment</p>
                                <p style="margin: 0; font-size: 1.25rem; font-weight: 600; color: {sentiment_color};">{data.get("sentiment", "N/A").title()}</p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                    with col3:
                        urgency = data.get("urgency", "low").lower()
                        urgency_color = "#FF3333" if urgency == "high" else ("#FFFF33" if urgency == "medium" else "#33FF66")
                        st.markdown(
                            f"""
                            <div style="background: rgba(255,255,255,0.05); border-left: 5px solid {urgency_color}; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                                <p style="margin: 0; font-size: 0.8rem; color: #888; text-transform: uppercase;">Urgency</p>
                                <p style="margin: 0; font-size: 1.25rem; font-weight: 600; color: {urgency_color};">{data.get("urgency", "N/A").title()}</p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                        
                    st.markdown("#### Extracted Entities")
                    entities = data.get("extracted_entities", [])
                    if entities:
                        st.info(", ".join(entities))
                    else:
                        st.write("None found.")
                        
                    st.markdown("#### Suggested Routing")
                    st.success(f"📌 {data.get('suggested_routing', 'N/A')}")
                    
                    with st.expander("View Raw JSON Response"):
                        st.json(data)
                elif response.status_code == 401:
                    st.error("🔑 API Key Error: Please check that you entered a valid Groq API Key in the sidebar configuration.")
                else:
                    st.error(f"API Error {response.status_code}: {response.text}")
            except Exception as e:
                st.error(f"Failed to connect to the API. Error: {str(e)}\n\nAPI_URL used: {API_URL}")

