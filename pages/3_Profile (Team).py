import streamlit as st
# import pandas as pd
from pathlib import Path
from PIL import Image


st.set_page_config(page_title="My Streamlit App", layout="wide", page_icon=":wave:")

# --- GENERAL SETTINGS ---
PAGE_TITLE = "Digital CV | David Gogovie"
PAGE_ICON = ":wave:" # "random" will give you a random emoji
NAME = "David Gogovie"
DESCRIPTION = """
Software / AI Engineer
"""
EMAIL = "david.gogovie@yahoo.com"
SOCIAL_MEDIA = {
  "YouTube": "https://youtu.be/eJhoR9M3WZs",
  "LinkedIn": "https://linkedin.com/in/david-gogovie-2962bb6a/",
  "GitHub": "https://github.com/davidgogovie",
  "Facebook": "https://web.facebook.com/david.gogovie",
  "Instagram": "https://instagram.com/david.gogovie/",
  "X": "https://x.com/DavidGogovie",
}
PROJECTS = {
  "Cashmon - Personalized Budget App for tracking daily income and expenses": "https://github.com/davidgogovie",
}

current_dir = Path(__file__).parent.parent if "__file__" in locals() else Path.cwd() # if not using a script file such as jupiter notebook then use Path.cwd()
css_file = current_dir / "styles" / "main.css"
cv_file = current_dir / "assets" / "cv.pdf"
logo = current_dir / "assets" / "logo-gray-back.png"
logo = Image.open(logo)
profile_pic = current_dir / "assets" / "profile-pic.png"

PAGES = {
  "🏠 Home": "app.py",
  "👱🏼 Profile (Team)": "pages/3_Profile (Team).py",
}

# --- LOAD CSS, PDF & PROFIL PIC ---
with open(css_file) as f:
  st.markdown("<style>{}</style>".format(f.read()), unsafe_allow_html=True)
with open(cv_file, "rb") as pdf_file:
  PDFbyte = pdf_file.read()
profile_pic = Image.open(profile_pic)

# --- SIDEBAR SECTION ---
with st.sidebar:
  st.page_link("app.py", label="Home", icon="🏠")
  st.page_link("pages/3_Profile (Team).py", label="Profile (Team)", icon="👱🏼")
  st.page_link("pages/budgetting.py", label="Budgetting", icon="👱🏼")

# --- HEAD SECTION ---
# cols = st.columns([1, 1, 1, 1, 1, 1])
# with cols[0]:
#   st.image(logo, width=50)
# with cols[1]:
#   st.write("CASHMON")
# with cols[5]:
#   st.write("SignUp")

# cols = st.columns(len(PAGES))
# if len(PAGES) == 2:
#   cols = st.columns([1, 6])
# elif len(PAGES) == 3:
#   cols = st.columns([1, 1, 5])
# for index, (page, link) in enumerate(PAGES.items()):
#   if cols[index].button(page):
#     # cols[index].write(f"[{page}]({link})")
#     st.switch_page(link)
cols = st.columns([1, 1])
selection = st.segmented_control(
  "",
  PAGES.keys(),
  # format_func=lambda x: options[x],
  selection_mode="single" # multi
)
with cols[0]:
  if selection:
    st.switch_page(PAGES[selection])
    # st.write(PAGES[selection])
st.write("---")

st.title("Welcome to the Team")
col1, col2 = st.columns(2, gap="small")
with col1:
  st.image(profile_pic, width=230)

with col2:
  st.title(NAME)
  st.write(DESCRIPTION)
  st.write("View / Download CV:")
  st.write("https://drive.google.com/file/d/1za2NEROhqeoyKVQGIuL2UJDTNv_8Yla_/view?usp=sharing")
  # st.download_button(
  #   label="Download CV",
  #   data=PDFbyte,
  #   file_name=cv_file.name,
  #   mime="application/octet-stream",
  # )
  st.write("**", EMAIL)

# --- SOCIAL LINKS ---
st.write("#")
cols = st.columns(len(SOCIAL_MEDIA))
for index, (platform, link) in enumerate(SOCIAL_MEDIA.items()):
  cols[index].write(f"[{platform}]({link})")
  # cols[index].link_button(platform, link)

# --- EXPERIENCE & QUALIFICATIONS ---
st.write("#")
st.subheader("Experience & Qualifications")
st.write(
  """
  - 10 Years experience writing code.
  - Good interpersonal skills.
  - Excellent team-player.
  - Strong hands on experience and knowledge in Python.
  - Strong hands on experience and knowledge in React.
"""
)

# --- SKILLS ---
st.write("#")
st.subheader("Hard Skills")
st.write(
  """
  - Programming: React, Next, Node / Express, PHP, C# / ASP.NET, C++, Java, HTML, CSS, JavaScript, TypeScript, R, Python, Ruby, T24 Globus, GraphQL, GoLang, Solidity
  - Data Visualization: MS Excel, Plotly, Matplotlib, Seaborn.
  - Modeling: Linear Regression, Logistic Regression, Decition Trees, OpenAI, LLM / NLP
  - Database: Postgres, MySQL, MongoDB, Firebase
  - Tools: PyTorch, Keras, TensorFlow, Microsoft Excel, Git/GitHub, JWT, OAuth/Passport, Anaconda, Django, FastAPI, Flask API, Laravel, Jupiter Notebook, VS Code, Docker, Kubernetes, Webflow, Brackets, Render, Streamlit, Cloud Computing (AWS, Azure, GCP).
  - Operating System: Windows and Linux
"""
)

# --- WORK HISTORY ---
st.write("#")
st.subheader("Work History")
st.write("---")

# --- JOB 2
st.write(":wave:", "Globus T24 Software Developer | Global Solutions Ltd.")
st.write("August 2006 - November 2008 | Accra, Ghana")
st.write(
"""
- Assisted in the development and implementation of the Vault Management System (VMS) that keeps track of currencies at the Bank of Ghana.
- Assisted in the Bank PHB Nigeria T24/Globus Software Implementation.
"""
)

# --- JOB 1
st.write(":wave:", "Customer Service Officer | Central Medical Stores.")
st.write("June 2005 - Aug 2006 | Tema, Ghana.")
st.write(
"""
- Assisted in the implementation of an Inventory Control System to track the daily receipt and supply of medical items.
"""
)

# --- PROJECTS & ACCOMPLISHMENTS ---
st.write("#")
st.subheader("Projects & Accomplishments")
st.write("---")
# for project, link in PROJECTS.items():
#   st.write(f"[{project}]({link})")
st.write(
"""
-	WQU Applied AI Lab, Dec 2024 to Mar 2025. 
-	WQU Applied Data Science Lab, Jan 2025 to Jan 2025.
-	Search Engine Mobile App, Jan 2023 to Dec 2024.
-	Research on Computational Drug Discovery, Aug 2022 to Dec 2022.
-	Research on Short Term Trading, Jan 2020 to June 2020.
-	Business Process Automation Web App, Sept 2009 to Sept 2017.
"""
)
st.write("---")

st.markdown("© Copywrite 2025")