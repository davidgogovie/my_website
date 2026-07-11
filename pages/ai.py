import streamlit as st
# import pandas as pd
from pathlib import Path
from PIL import Image
from streamlit_lottie import st_lottie
# import requests # Required for loading from URL
import json
import base64

# st.Page() # Dynamic way of creating multi-page apps
# st.navigation()
# st.session_state['my_input'] = ''# to share content between multiple pages
# https://pfpmaker.com # for making awesome profile phots, just upload your image and choose background
# https://fonts.google.com/icons
# https://formsubmit.co

st.set_page_config(page_title="My Streamlit App", layout="wide", page_icon=":wave:")

def get_base64(bin_file):
  with open(bin_file, 'rb') as f:
    data = f.read()
  return base64.b64encode(data).decode()

def load_lottiefile(filepath: str):
  with open(filepath, "r") as f:
    return json.load(f)

current_dir = Path(__file__).parent.parent if "__file__" in locals() else Path.cwd().parent
css_file = current_dir / "styles" / "main.css"
logo = current_dir / "assets" / "logo.png"
logo = Image.open(logo)
la_money = current_dir / "assets" / "money.json"
la_money = load_lottiefile(la_money)
lottie_animation = current_dir / "assets" / "work-from-home.json"
lottie_animation = load_lottiefile(lottie_animation)
lottie_animation2 = current_dir / "assets" / "card-swiping.json"
lottie_animation2 = load_lottiefile(lottie_animation2)
animation = current_dir / "assets" / "work-from-home.gif"
animation = Image.open(animation)
banner_video_path = current_dir / "assets" / "banner-video.mp4"
# banner_video = Image.open(banner_video_path)
cashmon_banner_clean_path = current_dir / "assets" / "cashmon-banner-clean5.png"
cashmon_banner_clean = Image.open(cashmon_banner_clean_path)
money_in_hand_path = current_dir / "assets" / "money-in-hand.jpg"
money_in_hand = Image.open(money_in_hand_path)
bookeeping_original_path = current_dir / "assets" / "bookeeping-original.jpg"
bookeeping_original = Image.open(bookeeping_original_path)
money_hand_path = current_dir / "assets" / "money-hand.jpg"
money_hand = Image.open(money_hand_path)
money_doctor_path = current_dir / "assets" / "money-doctor.jpg"
money_doctor = Image.open(money_doctor_path)

PAGES = {
  "🏠 Home": "app.py",
  "🏠 Budgetting": "pages/budgetting.py",
  "🏠 Vault": "pages/vault.py",
  "🏠 Banking": "pages/banking.py",
  "🏠 AI": "pages/ai.py",
  "👱🏼 Profile (Team)": "pages/3_Profile (Team).py",
}

# --- LOAD CSS ---
with open(css_file) as f:
  st.markdown("<style>{}</style>".format(f.read()), unsafe_allow_html=True)

img_base64_header_video = get_base64(banner_video_path)
img_base64_header = get_base64(cashmon_banner_clean_path)

# st.html(
#   """
#   <style>
#     .st-key-header { background-color: #f8e9ee; }
#   </style>
#   """
# )
# st.html(
#   f"""
#   <style>
#     .st-key-header {{ background-image: url("data:image/jpg;base64,{img_base64}"); }}
#   </style>
#   """
# )
st.html(
  f"""
  <style>
  .stMainBlockContainer {{
    padding: 0rem;
    max-width: 100%;
  }}
  .st-key-header {{
    background-image: url("data:image/png;base64,{img_base64_header}");
    background-size: cover;
    background-position: center;
    padding: 20px;
    border-radius: 10px;
  }}
  .st-key-subheader {{
    background-color: #ffffff;
    background-size: cover;
    background-position: center;
    padding: 20px;
    border-radius: 10px;
  }}
  .st-key-footer {{
    background-color: #000000;
    background-size: cover;
    background-position: center;
    padding: 20px;
    border-radius: 10px;
  }}
  </style>
  """
)

# The main function
def main():
  header_container = st.container(
    # height = 500,
    key = 'header'
  )
  body_container = st.container(
    # height = 900,
    key = 'body'
  )
  footer_container = st.container(
    # height = 500,
    key = 'footer'
  )

  with header_container:
    # subheader_container = st.container(
    #   height = 100,
    #   key = 'subheader'
    # )
    # with subheader_container:
    cols = st.columns([3, 4])
    with cols[0]:
      st.image(logo, width = 50)
    with cols[1]:
      # st.page_link("app.py", label="Home", icon="🏠")
      # st.page_link("pages/3_Profile (Team).py", label="Profile (Team)", icon="👱🏼")
      selection = st.segmented_control(
        "",
        PAGES.keys(),
        # format_func=lambda x: options[x],
        selection_mode="single" # multi
      )
      # with cols[0]:
      if selection:
        st.switch_page(PAGES[selection])
        # st.write(PAGES[selection])
        return
    
    cols = st.columns([1, 1])
    with cols[0]:
      st.title("AI")
      st.header("Data Science / AI consulting services to give you insights into your business and to help you make informed decisions.")
      # st.write("Download it here: https://drive.google.com/file/d/1aakxwsR9oDkEqsM_fL_90W4yRNF19Fas/view?usp=sharing")
      st.write("Download here: https://drive.google.com/file/d/1vldEdRw9qB3fN1Pm5U8nPWQXTMTqeOP8/view?usp=sharing")

  # with body_container:
  #   cols = st.columns([1, 1])
  #   with cols[0]:
  #     st.subheader("Company Summary:")
  #     st.write(
  #       """
  #       We are a software development company with a dedicated team committed to make a difference through our decade of years of experience
  #       in software development. We aspire to create high quality user-friendly software products for not
  #       only businesses and financial institutions but for the life sciences as we continue to take inspiration from evolution.
  #       Suffice to say that we are creating the next wave of accounting software products that hides away
  #       complexities on the low level but presents familiar user-friendly interfaces on the high level.
  #       This is the philosophy we ascribe to and we look forward to your unwavering support.
  #       """
  #     )

  #   with cols[1]:
  #     st.subheader("Company History:")
  #     st.write(
  #       """
  #       The company idea was conceived way back in school and has undergone a series of
  #       re-engineering from 2013 to 2017 primarily focusing on the backend development. We decided
  #       in July 2025 to rebrand using cutting edge technologies and within a time frame of 3 months
  #       we've come up with one module which we have code named Cashmon meaning Cash Monitor - 
  #       basically a personalized budget app for tracking daily income / receipts and expenditure / transfers.
  #       Interestingly enough the idea of starting the company was born out of a need
  #       and we are excited about our progress because we know a lot of good things come out of similar
  #       situations and we look forward to succeed with you.
  #       """
  #     )

    # cols = st.columns([1, 1])
    # if lottie_animation2:
    #   with cols[0]:
    #     st.subheader("Install Sample")
    #     st.write("Want to have a feel? Check out the download link below for the app - Cashmon. This is beta version for testing.")
    #     st.write("Download it here: https://drive.google.com/file/d/1aakxwsR9oDkEqsM_fL_90W4yRNF19Fas/view?usp=sharing")
    #   with cols[1]:
    #     st_lottie(lottie_animation2, key="my_lottie_animation2", height=200, width=200, speed=1, loop=True, quality='high')

  with footer_container:
    cols = st.columns([1, 1])
    with cols[0]:
      if lottie_animation:
        st_lottie(lottie_animation, key="my_lottie_animation", height="auto", width="auto", speed=1, loop=True, quality='high')
      else:
        st.write("Could not load Lottie animation.")
      # if lottie_animation2:
      #   st_lottie(la_money, key="my_la_money", height="auto", width="auto", speed=1, loop=True, quality='high')
      # else:
      #   st.write("Could not load Lottie animation2.")
    with cols[1]:
      st.subheader("Get in Touch with Us: 📬")
      contact_form = """
      <form action="https://formsubmit.co/5d13471df8878db4cddd4fb69446c480" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your name" required>
        <input type="email" name="email" placeholder="Your email" required>
        <textarea name="message" placeholder="Questions and recommendations"></textarea>
        <button type="submit">Send</button>
      </form>
      """
      st.markdown(contact_form, unsafe_allow_html = True)

    
    st.markdown("© Copywrite 2025")

  # st.write("---")
  # st.divider()
  # st.image(money_in_hand, width = 1000)
  # st.image(bookeeping_original, width = 1000)
  # st.image(money_doctor, width = 1000)

if __name__ == "__main__":
  main()