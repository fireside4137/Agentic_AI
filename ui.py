import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title = "Youtube Video Analyzer",
    layout="centered"
)

st.title("AI Youtube video Analyzer")


#cache - fast access, temporary storage => most frequently accessed
@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

# input space
video_url = st.text_input("Enter Youtube Video Link") #string

button = st.button("Analyze Video") # stored as True for clicked, False for not clicked

if video_url and button:
    with st.spinner("Analyzing Video..."):
        response = agent.run(
            f"Analyze this video : {video_url}"
        )

    st.markdown("Analysis report of the Video")
    st.markdown(response.content)
