import streamlit as st
import sys
import os

sys.path.append(os.path.abspath("."))

from modules.parser import parse_resume
from modules.scraper import get_all_internships
from modules.matcher import match_jobs
from modules.scorer import score_jobs
from utils.helpers import save_to_csv, convert_to_csv_bytes


st.set_page_config(page_title="Internship Finder", layout="wide")

st.title("🚀 Smart Internship Finder")
st.write("Find the best internships based on your skills")

if "applied_jobs" not in st.session_state:
    st.session_state.applied_jobs = set()


# 🎛️ Sidebar Filters
st.sidebar.header("🔍 Filters")

min_stipend = st.sidebar.slider("Minimum Stipend (₹)", 0, 50000, 0, step=1000)
remote_only = st.sidebar.checkbox("Work From Home Only")
location_filter = st.sidebar.text_input("Preferred Location (optional)")


# 📂 Upload Resume
uploaded_file = st.file_uploader("📄 Upload your resume (PDF)", type=["pdf"])


if uploaded_file:
    temp_path = "data/temp_resume.pdf"

    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("Resume uploaded successfully ✅")

    if st.button("🔍 Find Internships"):
        # STEP 1: Parse Resume
        resume_data = parse_resume(temp_path)
        skills = resume_data["skills"]

        # STEP 2: Scrape
        with st.spinner("Fetching internships from multiple platforms... 🌐"):
            internships = get_all_internships()

        if not internships:
            st.error("No internships found")
        else:
            st.success(f"Found {len(internships)} internships")

            # STEP 3: Match
            matched = match_jobs(skills, internships)

            # STEP 4: Score
            scored = score_jobs(matched)
            
            # Save all scored results
            save_to_csv(scored, "data/results.csv")
            
            # Cache results in session state to persist across checkbox clicks
            st.session_state.scored_jobs = scored
            st.session_state.skills = skills

    # DISPLAY LOGIC outside the button condition
    if "scored_jobs" in st.session_state:
        st.subheader("🧠 Your Skills")
        st.write(st.session_state.skills)

        # 🎯 APPLY FILTERS
        filtered_jobs = []

        for job in st.session_state.scored_jobs:
            stipend_val = job.get("stipend_value", 0)

            # Filter 1: Minimum stipend
            if stipend_val < min_stipend:
                continue

            # Filter 2: Remote only
            if remote_only and "work from home" not in job["location"].lower():
                continue

            # Filter 3: Location
            if location_filter:
                if location_filter.lower() not in job["location"].lower():
                    continue

            filtered_jobs.append(job)

        # Sort after filtering
        filtered_jobs = sorted(filtered_jobs, key=lambda x: x["final_score"], reverse=True)

        st.subheader("🔥 Top Internships for You")
        
        # Export filtered button
        csv_data = convert_to_csv_bytes(filtered_jobs)
        st.download_button(
            label="📥 Download Results as CSV",
            data=csv_data,
            file_name="internship_results.csv",
            mime="text/csv"
        )

        if not filtered_jobs:
            st.warning("No internships match your filters 😢")
        else:
            for job in filtered_jobs[:10]:
                st.markdown(f"""
                ### {job['title']}
                **🏢 Company:** {job['company']}  
                **📍 Location:** {job['location']}  
                **💰 Stipend:** {job['stipend']}  
                **🎯 Match Score:** {job['match_score']}  
                **⚡ Final Score:** {job['final_score']}  

                [👉 Apply Here]({job['link']})
                """)

                is_applied = job["link"] in st.session_state.applied_jobs
                applied = st.checkbox("✅ Mark as Applied", value=is_applied, key=f"apply_{job['link']}")
                
                if applied and not is_applied:
                    st.session_state.applied_jobs.add(job["link"])
                    save_to_csv([job], "data/applied_jobs.csv", mode='a')
                elif not applied and is_applied:
                    st.session_state.applied_jobs.remove(job["link"])

                st.markdown("---")