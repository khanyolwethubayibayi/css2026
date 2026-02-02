# -*- coding: utf-8 -*-
"""
Created on Fri Jan 30 09:40:31 2026

@author: BAYIBAYIK
"""
import streamlit as st

st.set_page_config(page_title="Khanyolwethu Bayibayi | Data Analyst Portfolio", layout="wide")

# ================= HEADER =================
st.title("📊 Khanyolwethu Bayibayi")
st.subheader("Aspiring Data Analyst | Mathematical Sciences Graduate")

st.markdown("---")

# ================= PROFILE SECTION =================
col1, col2 = st.columns([1, 2])

with col1:
    st.image(
        "https://osswalinfo.com/wp-content/uploads/2024/06/How-To-Take-Your-Data-Analytics-Approach-To-The-Next-Level-in-2023.jpg",
        caption="Data Analytics & Business Intelligence"
    )

with col2:
    st.header("Professional Profile")
    st.write("""
I have completed the academic requirements for an **Advanced Diploma in Mathematical Sciences** 
and gained practical experience as a **Data Analyst Intern**. I specialize in data cleaning, 
exploratory data analysis, statistical interpretation, and transforming raw data into meaningful insights. 

I bring strong programming skills in **Python and SQL**, along with reporting and visualization 
using **Excel and Power BI**. My background combines mathematical thinking with practical 
analytics experience to solve real-world problems.
""")

st.markdown("---")

# ================= EDUCATION =================
st.header("🎓 Education")

st.write("**Cape Peninsula University of Technology**")
st.write("• Postgraduate Diploma in Mathematical Science (currently pursuing)")
st.write("• Advanced Diploma in Mathematical Sciences (completed 2025)")
st.write("• Diploma in Mathematical Sciences (completed 2024)")

st.write("**J.S. Skenjana Senior Secondary School**")
st.write("• Matric Completed (2020)")

st.markdown("---")

# ================= EXPERIENCE =================
st.header("💼 Professional Experience")

st.subheader("Data Analyst Intern — Cape Peninsula University of Technology")
st.write("📅 June 2025 – December 2025")
st.write("""
• Performed data cleaning and preprocessing  
• Conducted exploratory data analysis  
• Assisted in reporting and data visualization  
• Worked with Python, SQL, and Excel to extract insights  
""")

st.subheader("Store Assistant — Mr Price Group")
st.write("📅 December 2023 – February 2024")
st.write("""
• Customer service and operations support  
• Developed teamwork, communication, and responsibility skills  
""")

st.markdown("---")

# ================= SKILLS
st.header("🛠 Technical Skills")

col1, col2, col3 = st.columns(3)

col1.write("""
**Programming**
- Python  
- SQL  
- R  
""")

col2.write("""
**Data Tools**
- Excel  
- Power BI  
- SAS  
- MS Access  
""")

col3.write("""
**Core Strengths**
- Data Analysis  
- Problem Solving  
- Statistical Thinking  
- Communication  
""")

st.markdown("---")

# ================= CONTACT =================
st.header("📞 Contact Information")

st.success("📧 khanyolwethubayibayi@gmail.com")
st.write("📱 078 375 6703 ")
st.write("📍 Cape Town, South Africa")

st.markdown("---")
st.caption("Built with Streamlit • Data Analyst Portfolio")

