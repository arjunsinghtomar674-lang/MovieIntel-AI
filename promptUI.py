
import streamlit as st
import json

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CineSage | AI Movie Extractor",
    page_icon="🎬",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #FFFFFF;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #A0A0A0;
    font-size: 16px;
    margin-bottom: 35px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #E5E7EB;
    margin-top: 20px;
}

div.stButton > button {
    background-color: #E50914;
    color: white;
    border-radius: 8px;
    border: none;
    height: 48px;
    font-weight: 700;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #B20710;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #1B1F2A;
    padding: 18px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOAD ENVIRONMENT ----------------

load_dotenv()


# ---------------- INITIALIZE MODEL ----------------

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)


# ---------------- PYDANTIC MODEL ----------------

class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str


# ---------------- OUTPUT PARSER ----------------

parser = PydanticOutputParser(
    pydantic_object=Movie
)


# ---------------- PROMPT TEMPLATE ----------------

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Extract Movie Information from the paragraph.
        {format_instruction}
        """
    ),
    ("human", "{paragraph}")
])


# ---------------- UI HEADER ----------------

st.markdown(
    '<div class="main-title">🎬 CineSage</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your AI-powered Movie Information Extractor</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- USER INPUT ----------------

st.markdown(
    '<div class="section-title">🎥 Enter Movie Description</div>',
    unsafe_allow_html=True
)

with st.form("movie_form"):

    para = st.text_area(
        "Movie Paragraph",
        placeholder="Enter a movie paragraph here...\n\nExample: Inception is a science fiction thriller released in 2010...",
        height=180
    )

    submit = st.form_submit_button(
        "✨ Extract Movie Information"
    )


# ---------------- PROCESS INPUT ----------------

if submit:

    if not para.strip():

        st.warning("Please enter a movie paragraph first.")

    else:

        try:

            with st.spinner("Analyzing movie details with AI..."):

                final_prompt = prompt.invoke({
                    "paragraph": para,
                    "format_instruction":
                        parser.get_format_instructions()
                })

                response = model.invoke(final_prompt)

                movie_data = parser.parse(response.content)

            st.success("Movie information extracted successfully!")

            st.divider()

            # ---------------- MOVIE TITLE ----------------

            st.markdown(
                f"## 🎬 {movie_data.title}"
            )

            # ---------------- MOVIE DETAILS ----------------

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Release Year",
                    movie_data.release_year
                    if movie_data.release_year is not None
                    else "N/A"
                )

            with col2:
                st.metric(
                    "IMDb Rating",
                    movie_data.rating
                    if movie_data.rating is not None
                    else "N/A"
                )

            with col3:
                st.metric(
                    "Director",
                    movie_data.director or "N/A"
                )

            st.divider()

            # ---------------- GENRE ----------------

            st.markdown("### 🎭 Genres")

            if movie_data.genre:
                st.write(" • ".join(movie_data.genre))
            else:
                st.write("Not available")

            # ---------------- CAST ----------------

            st.markdown("### ⭐ Cast")

            if movie_data.cast:
                st.write(" • ".join(movie_data.cast))
            else:
                st.write("Not available")

            # ---------------- SUMMARY ----------------

            st.markdown("### 📝 Movie Summary")

            st.info(movie_data.summary)

            st.divider()

            # ---------------- JSON OUTPUT ----------------

            with st.expander("🔍 View Structured JSON Output"):

                st.json(movie_data.model_dump())

            # ---------------- DOWNLOAD JSON ----------------

            json_data = movie_data.model_dump_json(indent=4)

            st.download_button(
                label="⬇️ Download Movie Data (JSON)",
                data=json_data,
                file_name="movie_details.json",
                mime="application/json"
            )

        except Exception as e:

            st.error(f"Something went wrong: {str(e)}")


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center style='color:gray;'>"
    "Built with ❤️ using LangChain, Groq, Pydantic & Streamlit"
    "</center>",
    unsafe_allow_html=True
)
