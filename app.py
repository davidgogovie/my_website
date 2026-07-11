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

current_dir = Path(__file__).parent if "__file__" in locals() else Path.cwd()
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
cashmon_banner_clean_path = current_dir / "assets" / "cashmon-banner-clean.png"
cashmon_banner_clean = Image.open(cashmon_banner_clean_path)
money_in_hand_path = current_dir / "assets" / "money-in-hand.jpg"
money_in_hand = Image.open(money_in_hand_path)
bookeeping_original_path = current_dir / "assets" / "bookeeping-original.jpg"
bookeeping_original = Image.open(bookeeping_original_path)
money_hand_path = current_dir / "assets" / "money-hand.jpg"
money_hand = Image.open(money_hand_path)
vault_path = current_dir / "assets" / "vault.jpg"
vault = Image.open(vault_path)
banking_path = current_dir / "assets" / "banking.jpg"
banking = Image.open(banking_path)
money_doctor_path = current_dir / "assets" / "money-doctor.jpg"
money_doctor = Image.open(money_doctor_path)
ai_path = current_dir / "assets" / "ai.jpg"
ai = Image.open(ai_path)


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
video_html = f'''
  <style>
  #myVideo {{
    position: fixed;
    right: 0;
    bottom: 0;
    min-width: 100%; 
    min-height: 100%;
    z-index: -1;
  }}
  </style>
  <video autoplay muted loop id="myVideo">
    <source src="data:video/mp4;base64,{img_base64_header_video}" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
'''
# background-image: url("data:video/mp4;base64,{img_base64_header_video}");
# background-image: url("data:image/png;base64,{img_base64_header}");
# 03a9f4 = cyan
# f8e9ee = light pink
# ff7ea9 = pink
# e0aabc = dark pink
st.html(
  f"""
  <style>
  .stMainBlockContainer {{
    padding: 1rem;
    max-width: 100%;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    # justify-content: center;
  }}
  .st-key-header {{
    # background-image: url("data:image/png;base64,{img_base64_header}");
    # background-size: cover;
    # background-position: center;
    # padding: 20px;
    # border-radius: 10px;
    # text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  # .st-key-subheader {{
  #   background-color: #ffffff;
  #   background-size: cover;
  #   background-position: center;
  #   padding: 20px;
  #   border-radius: 10px;
  # }}
  .st-key-subscribe {{
    background-color: #e0aabc;
    background-size: cover;
    background-position: center;
    padding: 20px;
    border-radius: 10px;
    # text-align: center;
    # display: flex;
    # flex-direction: column;
    # align-items: center;
  }}
  .st-key-body {{
    # background-color: #000000;
    # background-size: cover;
    # background-position: center;
    # padding: 20px;
    # border-radius: 10px;
    # text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  .st-key-footer {{
    # background-color: #000000;
    # background-size: cover;
    # background-position: center;
    # padding: 20px;
    # border-radius: 10px;
    # text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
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
  subscribe_container = st.container(
    # height = 900,
    key = 'subscribe'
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

    # cols = st.columns([3, 4])
    # with cols[0]:
    #   st.image(logo, width = 50)
    # with cols[1]:
    #   # st.page_link("app.py", label="Home", icon="🏠")
    #   # st.page_link("pages/3_Profile (Team).py", label="Profile (Team)", icon="👱🏼")
    #   selection = st.segmented_control(
    #     "",
    #     PAGES.keys(),
    #     # format_func=lambda x: options[x],
    #     selection_mode="single" # multi
    #   )
    #   # with cols[0]:
    #   if selection:
    #     st.switch_page(PAGES[selection])
    #     # st.write(PAGES[selection])
    #     return

    st.title("Cashmon")
    st.header("Money Management System.")
    st.image(logo, width = 70)
    st.write("Visit our new website:")
    st.write("https://cashmon.netlify.app/")
    st.write("Free download here:")
    # st.write("https://drive.google.com/file/d/1aakxwsR9oDkEqsM_fL_90W4yRNF19Fas/view?usp=sharing")
    st.write("https://drive.google.com/file/d/1vldEdRw9qB3fN1Pm5U8nPWQXTMTqeOP8/view?usp=sharing")

  with subscribe_container:
    st.subheader("Subscribe to Receive a Purchase Approval: 📬")
    contact_form = """
    <form class="form-group-floating" action="https://formsubmit.co/5d13471df8878db4cddd4fb69446c480" method="POST">
      <input type="hidden" name="_captcha" value="false">
      <input type="text" name="phone" placeholder="Your phone number" required>
      <input type="text" name="device" placeholder="Your device info" required>
      <input type="email" name="email" placeholder="Your email" required>
      <input type="text" name="refer" placeholder="Your referral phone number">
      <textarea name="message" placeholder="Your message"></textarea>
      <button type="submit">Subscribe</button>
    </form>
    """
    st.markdown(contact_form, unsafe_allow_html = True)
    
  with body_container:
    st.title("All-in-One App")
    st.write("for all businesses and for personal use")

    st.title("1/5. Budgetting")
    st.header("Track your daily income and expenditure")
    st.image(money_hand, width = 250)
    st.write("---")

    st.title("2/5. Vault")
    st.header("Track money received and transferred between bank vaults")
    st.image(vault, width = 250)
    st.write("---")

    st.title("3/5. Banking")
    st.header("Track deposits and withdrawals by bank customers")
    st.image(banking, width = 250)
    st.write("---")

    # st.title("4/5. AI & Financial Trading")
    # st.header("Artificial Intelligence consulting services to give you insights into your business and to help you make informed decisions.")
    # st.image(ai, width = 250)
    # st.write("---")

    # st.title("5/5. OMICS")
    # st.header("Computational Drug Discovery & DNA Sequence Analysis")
    # st.image(money_doctor, width = 250)
    # st.write("---")

    # if lottie_animation:
    #   st_lottie(lottie_animation, key="my_lottie_animation", height="auto", width="auto", speed=1, loop=True, quality='high')
    # else:
    #   st.write("Could not load Lottie animation.")

  # with body_container:
  #   st.title("Screenshots")
  #   image_data = {
  #     "Welcome": current_dir / "assets" / "cashmon_welcome.jpg",
  #     "Dashboard": current_dir / "assets" / "cashmon_dashboard.jpg",
  #     "Budget": current_dir / "assets" / "cashmon_budget.jpg",
  #   }
  #   cols = st.columns([1, 1, 1])
  #   with cols[1]:
  #     selected_label = st.select_slider(
  #       "Choose an image",
  #       options=list(image_data.keys()),
  #       value=list(image_data.keys())[0]
  #     )
  #     st.image(image_data[selected_label], width = 200, caption=selected_label)
  #   st.write("---")

  with footer_container:    
    st.markdown("© Copywrite 2025")

  # st.write("---")
  # st.divider()
  # st.image(money_in_hand, width = 1000)
  # st.image(bookeeping_original, width = 1000)
  # st.image(money_doctor, width = 1000)

if __name__ == "__main__":
  main()