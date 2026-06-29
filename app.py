import streamlit as st
import asyncio
import os
from dotenv import load_dotenv

from run_synthesis import synthesize, sanitize

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Design Research Synthesis", page_icon="📝", layout="wide")

st.title("📝 Design Research Synthesis Agent")
st.markdown("Turn messy user-research notes into structured design insights—pain points, themes, and personas—in one run.")

# Check for API key
if not os.getenv("GOOGLE_API_KEY"):
    st.error("⚠️ GOOGLE_API_KEY is missing. Please add it to your .env file.")
    st.stop()

st.sidebar.header("About")
st.sidebar.info(
    "This agent automatically processes your raw user research notes "
    "by running them through a sequence of three AI specialists:\n\n"
    "1. **Extractor**: Finds pain points & quotes\n"
    "2. **Clusterer**: Groups them into themes\n"
    "3. **Persona Builder**: Creates personas from themes"
)

# Input section
notes_input = st.text_area(
    "Paste your interview notes or research transcripts here:",
    height=300,
    placeholder="Interviewer: Can you tell me about...\nUser: Sure, one thing I struggle with is..."
)

if st.button("Synthesize Notes", type="primary"):
    if not notes_input.strip():
        st.warning("Please enter some notes to synthesize.")
    else:
        with st.spinner("Agents are analyzing your notes. This may take a minute..."):
            try:
                # Sanitize input first
                sanitized_notes = sanitize(notes_input)
                
                # Run the async synthesize function
                results = asyncio.run(synthesize(sanitized_notes))
                
                st.success("Synthesis complete!")
                
                # Display results in tabs for better readability
                tab1, tab2, tab3 = st.tabs(["🔴 Pain Points", "🧩 Themes", "👤 Personas"])
                
                with tab1:
                    st.markdown(results.get("pain_points", "No pain points found."))
                
                with tab2:
                    st.markdown(results.get("themes", "No themes found."))
                    
                with tab3:
                    st.markdown(results.get("personas", "No personas found."))
                    
            except Exception as e:
                st.error(f"An error occurred during synthesis: {str(e)}")
