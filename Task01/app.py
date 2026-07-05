import os
import streamlit as st
from google import genai
from google.genai import errors

# Configure the Streamlit page layout
st.set_page_config(
    page_title="Prompting Basics Playground",
    page_icon="✨",
    layout="wide"
)

def init_genai_client():
    """Initializes and returns the Google GenAI client securely."""
    # Check Streamlit secrets first, fallback to environment variables
    api_key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    
    if not api_key:
        st.error("🚨 **API Key Missing!** Please set GEMINI_API_KEY in `.streamlit/secrets.toml` or as an environment variable.")
        st.stop()
        
    return genai.Client(api_key=api_key)

def main():
    st.title("Prompting Basics Playground")
    st.markdown("Compare how the `gemini-2.5-flash` model responds to vague vs. detailed instructions.")
    
    client = init_genai_client()

    # Define the side-by-side layout
    col1, col2 = st.columns(2)

    with col1:
        vague_prompt = st.text_area(
            "Vague/Basic Prompt",
            height=150,
            placeholder="e.g., Write a python script for a website.",
            key="vague_input"
        )

    with col2:
        detailed_prompt = st.text_area(
            "Specific/Detailed Prompt",
            height=150,
            placeholder="e.g., Act as an expert Python developer. Write a Flask web app that connects to a SQLite database...",
            key="detailed_input"
        )

    # Centered, full-width button
    st.write("") # Add a little vertical spacing
    run_comparison = st.button("Run Comparison", use_container_width=True, type="primary")

    # Execution and output handling
    if run_comparison:
        if not vague_prompt.strip() or not detailed_prompt.strip():
            st.warning("⚠️ Please enter text in both prompt boxes before running the comparison.")
            return

        with st.spinner("Generating responses from Gemini 2.5 Flash..."):
            try:
                # Execute API calls sequentially
                response_vague = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=vague_prompt
                )
                
                response_detailed = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=detailed_prompt
                )
                
                # Render results underneath their respective columns
                st.divider()
                res_col1, res_col2 = st.columns(2)
                
                with res_col1:
                    st.subheader("Result: Vague Prompt")
                    st.info(response_vague.text)
                    
                with res_col2:
                    st.subheader("Result: Detailed Prompt")
                    st.success(response_detailed.text)

            except errors.APIError as e:
                st.error(f"API Error occurred: {e}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
