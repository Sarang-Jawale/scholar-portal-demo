import streamlit as st
import streamlit.components.v1 as components

# 1. Configure the Streamlit page to use the full width of the browser
st.set_page_config(
    page_title="National Archives of India - Scholar Portal",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Hide Streamlit's default header and footer for a cleaner look
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            /* Adjust padding to remove empty space at the top */
            .block-container {
                padding-top: 0rem;
                padding-bottom: 0rem;
            }
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# 3. Read and render the HTML file
try:
    with open("index.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # We set a large height and enable scrolling so the full portal can be explored
    components.html(html_content, height=1200, scrolling=True)
    
except FileNotFoundError:
    st.error("Could not find index.html. Please ensure it is in the same directory as app.py.")