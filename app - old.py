import streamlit as st
import pandas as pd
from pathlib import Path
from PIL import Image
from streamlit_lottie import st_lottie
import requests # Required for loading from URL
import json

# st.Page() # Dynamic way of creating multi-page apps
# st.navigation()
# st.session_state['my_input'] = ''# to share content between multiple pages
# https://pfpmaker.com # for making awesome profile phots, just upload your image and choose background
# https://fonts.google.com/icons
# https://formsubmit.co

st.set_page_config(page_title="My Streamlit App", layout="wide", page_icon=":wave:")

def load_lottiefile(filepath: str):
  with open(filepath, "r") as f:
    return json.load(f)

current_dir = Path(__file__).parent if "__file__" in locals() else Path.cwd()
css_file = current_dir / "styles" / "main.css"
logo = current_dir / "assets" / "logo-gray-back.png"
logo = Image.open(logo)
la_money = current_dir / "assets" / "money.json"
la_money = load_lottiefile(la_money)
lottie_animation = current_dir / "assets" / "work-from-home.json"
lottie_animation = load_lottiefile(lottie_animation)
lottie_animation2 = current_dir / "assets" / "card-swiping.json"
lottie_animation2 = load_lottiefile(lottie_animation2)
animation = current_dir / "assets" / "work-from-home.gif"
animation = Image.open(animation)

PAGES = {
  "🏠 Home": "app.py",
  "👱🏼 Profile (Team)": "pages/3_Profile (Team).py",
}

# --- LOAD CSS ---
with open(css_file) as f:
  st.markdown("<style>{}</style>".format(f.read()), unsafe_allow_html=True)

# The main function
def main():
  # --- SIDEBAR SECTION ---
  with st.sidebar:
    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/3_Profile (Team).py", label="Profile (Team)", icon="👱🏼")

  # --- HEAD SECTION ---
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
      return
  st.write("---")

  cols = st.columns([3, 1])
  with cols[0]:
    st.title("Welcome to the Money Management App CASHMON")
  with cols[1]:
    st.image(logo, width = 100)

  # st.markdown("Example of material icon :wave: :material/contact_mail:") # check_circle
  # st.button("Click me", icon="🙏")
  # selection = st.segmented_control(
  #   "Directions",
  #   ["North", "East", "South", "West"],
  #   # format_func=lambda x: options[x],
  #   selection_mode="multi" # multi
  # )
  # # selection = st.pills(
  # #   "Directions",
  # #   ["North", "East", "South", "West"],
  # #   # format_func=lambda x: options[x],
  # #   selection_mode="single" # multi
  # # )
  # st.markdown(selection)
  # st.button("Primary", type="primary")
  # st.button("Secondary", type="secondary")
  # st.button("Tertiary", type="tertiary", key="tertiary-button") # the class name will be .st-key-tertiary-button
  # st.link_button("Link Button", "https://facebook.com")
  

  # st.image(animation, width=200)
  cols = st.columns([1, 3])
  if lottie_animation:
    with cols[0]:
      st_lottie(lottie_animation, key="my_lottie_animation", height=200, width=200, speed=1, loop=True, quality='high')
    with cols[1]:
      st.subheader("Company Summary:")
      st.write(
        """
        We are a software development company with a dedicated team committed to make a difference through our decade of years of experience
        in software development. We aspire to create high quality user-friendly software products for not
        only businesses and financial institutions but for the life sciences as we continue to take inspiration from evolution.
        Suffice to say that we are creating the next wave of accounting software products that hides away
        complexities on the low level but presents familiar user-friendly interfaces on the high level.
        This is the philosophy we ascribe to and we look forward to your unwavering support.
        """
      )
  else:
    st.write("Could not load Lottie animation.")

  
  cols = st.columns([1])
  if lottie_animation:
    with cols[0]:
      st.subheader("Company History:")
      st.write(
        """
        The company idea was conceived way back in school and has undergone a series of
        re-engineering from 2013 to 2017 primarily focusing on the backend development. We decided
        in July 2025 to rebrand using cutting edge technologies and within a time frame of 3 months
        we've come up with one module which we have code named Cashmon meaning Cash Monitor - 
        basically a personalized budget app for tracking daily income / receipts and expenditure / transfers.
        Interestingly enough the idea of starting the company was born out of a need
        and we are excited about our progress because we know a lot of good things come out of similar
        situations and we look forward to succeed with you.
        """
      )
  else:
    st.write("Could not load Lottie animation.")
  
  
  st.subheader("Key Features")
  st.write(
    """
    Sign-up / Login, Multi-currencly, Multi-lingual, Dashboards, Reporting (PDF, CSV), Backups (Export / Import).
    """
  )
  # image_paths = [
  #   current_dir / "assets" / "cashmon_welcome.jpg",
  #   current_dir / "assets" / "cashmon_dashboard.jpg",
  #   current_dir / "assets" / "cashmon_budget.jpg",
  # ]
  # st.title("Screenshots")
  # image_index = st.slider(
  #   "Select an image",
  #   min_value=0,
  #   max_value=len(image_paths) - 1,
  #   value=0,
  #   step=1
  # )
  # st.image(image_paths[image_index], caption=f"Image {image_index + 1}")

  
  
  st.title("Screenshots")
  image_data = {
    "Welcome": current_dir / "assets" / "cashmon_welcome.jpg",
    "Dashboard": current_dir / "assets" / "cashmon_dashboard.jpg",
    "Budget": current_dir / "assets" / "cashmon_budget.jpg",
  }
  cols = st.columns([1, 1, 1])
  with cols[1]:
    selected_label = st.select_slider(
      "Choose an image",
      options=list(image_data.keys()),
      value=list(image_data.keys())[0]
    )
    st.image(image_data[selected_label], width = 200, caption=selected_label)
  st.write("---")
  
#   st.subheader("About")
#   st.write(
#   """
#   CASHMON is committed to delivering high-quality solutions and exceptional service. With a passion for innovation and customer satisfaction, we strive to create products and experiences that make a difference. Our team is dedicated to understanding the needs of our clients and providing tailored solutions that drive success. Whether through cutting-edge technology, expert craftsmanship, or outstanding support, we are here to help you achieve your goals.
#   """
#   )
#   st.write("---")

#   st.subheader("Brand Values")
#   st.write(
#   """
#   At CASHMON, our values shape everything we do. We believe in integrity, innovation, and customer-centricity, ensuring that every product and service meets the highest standards. Collaboration and creativity drive our approach, allowing us to adapt, grow, and continuously improve. Above all, we are committed to making a positive impact, fostering trust, and delivering value to our customers and communities.
#   """
#   )
#   st.write("---")

  cols = st.columns([3, 1])
  if lottie_animation2:
    with cols[0]:
      st.subheader("Install Sample")
      st.write("Want to have a feel? Check out the download link below for the app - Cashmon. This is beta version for testing.")
      st.write("Download it here: https://drive.google.com/file/d/1aakxwsR9oDkEqsM_fL_90W4yRNF19Fas/view?usp=sharing")
    with cols[1]:
      st_lottie(lottie_animation2, key="my_lottie_animation2", height=200, width=200, speed=1, loop=True, quality='high')

  cols = st.columns([1, 3])
  if lottie_animation2:
    with cols[0]:
      st_lottie(la_money, key="my_la_money", height=200, width=200, speed=1, loop=True, quality='high')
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

  st.write("---")

  st.markdown("© Copywrite 2025")
    

if __name__ == "__main__":
  main()







# # The main function
# def main():
#   user_input = st.text_input("Enter your name:")
#   if st.button("Say Hello"):
#     st.write(f"Hello, {user_input}!")

#   data = pd.DataFrame({'col1': [1, 2, 3], 'col2': ['A', 'B', 'C']})
#   st.dataframe(data)
#   st.line_chart(data['col1'])

#   with st.sidebar:
#     st.header("Sidebar Options")
#     option = st.selectbox("Choose an option", ["Option 1", "Option 2"])