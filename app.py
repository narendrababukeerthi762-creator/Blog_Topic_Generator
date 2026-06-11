import streamlit as st
import re

from model import generate_blog

def is_valid_topic(topic):

    topic = topic.strip()

    if not topic:
        return False

    if topic.isdigit():
        return False

    if not re.search(r"[A-Za-z]", topic):
        return False

    if sum(c.isalpha() for c in topic) < 3:
        return False

    return True


st.set_page_config(
    page_title="Blog Outline Generator",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Blog Topic & Outline Generator")

st.write(
    "Generate blog titles and structured outlines using Generative AI"
)

topic = st.text_input("Enter Blog Topic")
audience = st.text_input("Enter Target Audience (Optional)")

if st.button("Generate Outline"):

    if topic == "":
        st.warning("Please enter a topic")

    elif not is_valid_topic(topic):

        # Creates a bad trace intentionally
        generate_blog(
            topic=f"INVALID INPUT: {topic}",
            audience="Validation Failed"
        )

        st.error(
            "Invalid Topic! Please enter a meaningful blog topic."
        )

    else:

        with st.spinner("Generating..."):
            result = generate_blog(
                topic,
                audience
            )

        st.success(
            "Outline Generated Successfully!"
        )

        st.markdown(
            f"## 📌 {result.blog_title}"
        )

        st.markdown(
            "### 🎯 Target Audience"
        )

        st.write(
            result.target_audience
        )

        st.markdown(
            "### ✍️ Writing Goal"
        )

        st.write(
            result.writing_goal
        )

        st.markdown(
            "### 📚 Blog Outline"
        )

        for i, section in enumerate(
            result.outline_sections,
            start=1
        ):
            st.write(
                f"{i}. {section}"
            )