
import streamlit as st

from blood_analysis import (
    extract_blood_values,
    generate_diet_plan
)


# Page Configuration
st.set_page_config(
    page_title="AI Blood Report Analyzer",
    page_icon="🩸",
    layout="wide"
)


# Application Header
st.title("🩸 AI Blood Report Analyzer")

st.write(
    "Upload your blood report and get AI-powered "
    "blood test extraction and general diet suggestions."
)

st.info(
    "This application provides educational information "
    "and does not replace professional medical advice."
)


# Image Upload
uploaded_file = st.file_uploader(
    "Upload your blood report",
    type=["png", "jpg", "jpeg"]
)


if uploaded_file:

    left_col, right_col = st.columns([1, 1])

    with left_col:

        st.subheader("Uploaded Report")

        st.image(
            uploaded_file,
            use_container_width=True
        )

    with right_col:

        st.subheader("Analysis")

        if st.button("Analyze Report", type="primary"):

            try:

                image_bytes = uploaded_file.getvalue()
                mime_type = uploaded_file.type

                # Stage 1
                with st.spinner("Extracting blood values..."):

                    extracted_values = extract_blood_values(
                        image_bytes,
                        mime_type
                    )

                st.success("Extraction completed!")

                st.subheader("Extracted Blood Values")

                st.markdown(extracted_values)

                # Stage 2
                with st.spinner("Generating diet plan..."):

                    diet_result = generate_diet_plan(
                        extracted_values
                    )

                st.success("Analysis completed!")

                st.subheader("Health Summary & Diet Plan")

                st.markdown(diet_result)

                # Download
                report = f"""
BLOOD REPORT ANALYSIS

EXTRACTED VALUES:

{extracted_values}

HEALTH SUMMARY AND DIET PLAN:

{diet_result}
"""

                st.download_button(
                    "Download Report",
                    data=report,
                    file_name="blood_report_analysis.txt",
                    mime="text/plain"
                )

            except Exception as e:

                st.error(f"Error: {str(e)}")

else:

    st.warning("Please upload a blood report first.")
