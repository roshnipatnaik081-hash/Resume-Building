from google import genai
import streamlit as st
client = genai.Client(api_key="AIzaSyAyu2TGY_aYrWO3u1wC-2tI6QMNosd3ZGk")
st.title("📄 Resume Builder")
name = st.text_input("Full Name")
email=st.text_input("Email")
education = st.text_area("Education")
phone_no=st.text_input("Phone no.")
skills = st.text_area("Skills")
projects = st.text_area("Projects")
experience=st.text_area("Experience")
career_objective = st.text_area("Career Objective")
if st.button("Generate summary"):
        resume_data = f"""
        Name: {name}
        Email:{email}
        Education: {education}
        Phone no.:{phone_no}
        Skills: {skills}
        Projects: {projects}
        Experience:{experience}
        Career Objective: {career_objective}
        
        """
        if st.button("View details"):
            resume_data = f"""
            Name: {name}
            Email:{email}
            Education: {education}
            Phone no.:{phone_no}
            Skills: {skills}
            Projects: {projects}
            Experience:{experience}
            Career Objective: {career_objective}
            
            """
        st.write(f"details\n{resume_data}")
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
        """
        Create a short, clear, professional resume summary
        based on the following student details.
        """,
        resume_data
        ]
    )
        st.subheader("📝 AI-Generated Resume Summary")
        st.success(response.text)
             
else:
    if name.strip() == "" or education.strip() == "" or skills.strip() == "":
        st.warning("Please fill at least Name, Education, and Skills")
