import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="🌾 Agri Bot",
    page_icon="🌾",
    layout="wide"
)

# ----------------------------
# Background + Light Theme CSS
# ----------------------------

page_bg = """
<style>

.stApp{
background-image:url("https://images.unsplash.com/photo-1500937386664-56d1dfef3854?w=1600");
background-size:cover;
background-position:center;
background-attachment:fixed;
}

/* Hide Streamlit Menu */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Main Container */

.main-container{
background:rgba(255,255,255,0.85);
padding:40px;
border-radius:25px;
backdrop-filter:blur(10px);
box-shadow:0px 8px 30px rgba(0,0,0,0.25);
margin-top:20px;
}

/* Title */

.title{
font-size:50px;
font-weight:800;
text-align:center;
color:#1B5E20;
margin-bottom:10px;
}

.subtitle{
font-size:20px;
text-align:center;
color:#4E944F;
margin-bottom:30px;
}

/* Text Area */

textarea{
background:white!important;
border-radius:15px!important;
font-size:18px!important;
border:2px solid #A5D6A7!important;
color:black!important;
}

/* Button */

.stButton>button{
background:linear-gradient(90deg,#43A047,#66BB6A);
color:white;
font-size:20px;
font-weight:bold;
border:none;
padding:12px 30px;
border-radius:15px;
width:100%;
transition:0.4s;
}

.stButton>button:hover{
background:linear-gradient(90deg,#2E7D32,#43A047);
transform:scale(1.03);
}

/* Success Box */

.response{
background:#F1F8E9;
padding:25px;
border-left:8px solid green;
border-radius:15px;
font-size:18px;
color:#222;
box-shadow:0px 5px 15px rgba(0,0,0,0.15);
}

/* Footer */

.footer{
text-align:center;
margin-top:25px;
color:#2E7D32;
font-weight:bold;
}

</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------

st.markdown(
"""
<div class="main-container">

<div class="title">
🌾 Agriculture Expert AI
</div>

<div class="subtitle">
Smart Farming Assistant powered by AI
</div>

</div>
""",
unsafe_allow_html=True,
)

# ----------------------------
# Question
# ----------------------------

question = st.text_area(
    "🌱 Enter your Agriculture Question",
    height=180,
    placeholder="Example: How to control leaf curl disease in tomato?"
)

# ----------------------------
# Ask Button
# ----------------------------

if st.button("🌿 Ask Agriculture Expert"):

    if question.strip() == "":
        st.warning("Please enter your question.")
        st.stop()

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3
    )

    prompt = ChatPromptTemplate.from_template(
"""
You are a Professional Agriculture Expert.

You answer ONLY agriculture related questions.

Topics include:

• Crops
• Soil
• Fertilizers
• Irrigation
• Organic Farming
• Seeds
• Harvesting
• Plant Diseases
• Weather
• Pesticides
• Livestock
• Horticulture
• Farm Equipment

If the user asks anything outside agriculture, reply exactly:

Sorry, I only answer Agriculture related questions.

Question:
{question}

Provide your answer in the following format:

# 🌱 Brief Explanation

# 🌿 Step-by-Step Guidance

# ✅ Advantages

# ❌ Disadvantages

# ⚠ Precautions

# 🌾 Best Practices

Keep the answer easy to understand for farmers.
"""
    )

    chain = prompt | llm

    with st.spinner("🌱 Thinking..."):

        response = chain.invoke(
            {
                "question": question
            }
        )

    st.markdown(
        f"""
<div class="response">

{response.content}

</div>
""",
        unsafe_allow_html=True,
    )

st.markdown(
"""
<div class="footer">

🌾 AI Agriculture Assistant | Helping Farmers with Smart Decisions 🌱

</div>
""",
unsafe_allow_html=True,
)