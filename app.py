import streamlit as st

st.title("🤖 Agentic AI Smart Research Assistant")

topic = st.text_input("Enter a Research Topic")

if st.button("Start Research"):

    st.subheader("Agent 1: Research Agent")
    research = f"Collected information about {topic}"
    st.success(research)

    st.subheader("Agent 2: Analysis Agent")
    analysis = f"Analyzed the key concepts and applications of {topic}"
    st.success(analysis)

    st.subheader("Agent 3: Report Agent")
    report = f"""
    Research Report on {topic}

    Overview:
    {topic} is an important field with many real-world applications.

    Key Findings:
    - Understanding of the topic
    - Major applications
    - Future opportunities

    Conclusion:
    {topic} has significant potential and is widely used in modern technology.
    """

    st.text_area("Final Report", report, height=250)