
import streamlit as st
from dotenv import load_dotenv

from neurohire.config import get_settings
from neurohire.graph import build_assessment_graph
from neurohire.resume_parser import extract_resume_text
from neurohire.report_generator import create_assessment_pdf
from neurohire.errors import NeuroHireError

load_dotenv()

st.set_page_config(
    page_title="NeuroHire AI",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.hero {
    padding: 1.5rem;
    border: 1px solid rgba(128,128,128,.3);
    border-radius: 16px;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🧠 NeuroHire AI")
    st.caption("Evidence-based recruitment intelligence")
    st.divider()
    st.markdown("### Workflow")
    st.write("1. Upload candidate resume")
    st.write("2. Enter job description")
    st.write("3. Optionally inspect GitHub")
    st.write("4. Generate assessment")
    st.divider()
    st.caption(
        "Resume documents are processed in this session. "
        "They are not intentionally saved to a database."
    )

st.markdown("""
<div class="hero">
<h1>NeuroHire AI</h1>
<p>Multi-agent recruitment intelligence and technical assessment</p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Evaluate candidate evidence, identify skill gaps, "
    "inspect public project work and prepare technical interviews."
)

if "assessment_result" not in st.session_state:
    st.session_state.assessment_result = None

left, right = st.columns(2)

with left:
    resume_file = st.file_uploader(
        "Candidate resume (PDF)",
        type=["pdf"]
    )

    github_username = st.text_input(
        "GitHub username (optional)",
        placeholder="Enter GitHub username"
    )

with right:
    job_description = st.text_area(
        "Job description",
        height=270,
        placeholder="Paste the complete job description..."
    )

run = st.button(
    "Run candidate assessment",
    type="primary",
    use_container_width=True
)

if run:
    st.session_state.assessment_result = None

    if resume_file is None:
        st.error("Please upload a resume PDF.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        try:
            settings = get_settings()

            if len(job_description) > settings.max_job_chars:
                raise NeuroHireError(
                    f"Job description exceeds the "
                    f"{settings.max_job_chars} character limit."
                )

            resume_text = extract_resume_text(
                resume_file.getvalue(),
                settings.max_resume_chars
            )

            graph = build_assessment_graph(settings)

            initial_state = {
                "resume_text": resume_text,
                "job_description": job_description.strip(),
                "github_username": github_username.strip(),
                "github_info": "",
                "candidate_profile": {},
                "job_profile": {},
                "match_analysis": {},
                "match_score": 0.0,
                "interview_questions": [],
                "recommendations": [],
                "errors": [],
            }

            with st.status(
                "Running multi-agent assessment...",
                expanded=True
            ) as status:

                st.write("Agent 1: Extracting candidate evidence")
                st.write("Agent 2: Analyzing job requirements")
                st.write("Agent 3: Inspecting public GitHub")
                st.write("Agent 4: Comparing candidate evidence")
                st.write("Agent 5: Calculating evidence coverage")
                st.write("Agent 6: Generating interview questions")
                st.write("Agent 7: Preparing recommendations")

                result = graph.invoke(initial_state)

                status.update(
                    label="Assessment completed",
                    state="complete",
                    expanded=False
                )

            st.session_state.assessment_result = result
            st.success("Assessment generated successfully.")

        except NeuroHireError as exc:
            st.error(str(exc))

        except Exception as exc:
            error_text = str(exc)
            st.error(f"Assessment failed: {error_text}")

            if "503" in error_text or "UNAVAILABLE" in error_text:
                st.warning(
                    "Gemini is temporarily unavailable. "
                    "Wait and try again."
                )
            elif "429" in error_text or "RESOURCE_EXHAUSTED" in error_text:
                st.warning(
                    "Gemini API quota or rate limit reached. "
                    "Check your API usage."
                )
            else:
                st.caption(
                    "Check your configuration, API availability "
                    "and terminal logs."
                )


result = st.session_state.assessment_result

if result:

    candidate = result.get("candidate_profile", {})
    job = result.get("job_profile", {})
    match = result.get("match_analysis", {})

    st.divider()
    st.header("Assessment overview")

    a, b, c, d = st.columns(4)

    a.metric(
        "Evidence coverage",
        f"{result.get('match_score', 0):.1f}%"
    )

    b.metric(
        "Requirements",
        len(job.get("requirements", []))
    )

    c.metric(
        "Matched",
        len(match.get("matched", []))
    )

    d.metric(
        "Partial / not evidenced",
        len(match.get("partial", []))
        + len(match.get("missing", []))
    )

    st.caption(
        "Weighted evidence coverage, not a hiring probability "
        "or measure of overall candidate ability."
    )

    tabs = st.tabs([
        "Candidate Profile",
        "Role Match",
        "GitHub Intelligence",
        "Interview Kit",
        "Recommendations",
        "Report"
    ])

    with tabs[0]:
        st.subheader(candidate.get("headline", "Candidate profile"))
        st.write(candidate.get("summary", ""))

        st.markdown("### Skills evidenced")

        skills = candidate.get("skills", [])

        if skills:
            st.dataframe(
                [
                    {
                        "Skill": item.get("name", ""),
                        "Evidence": item.get("evidence", ""),
                        "Source": item.get("source", "")
                    }
                    for item in skills
                ],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info(
                "No skills were confidently extracted. "
                "Review the resume text and extraction result."
            )

        st.markdown("### Projects and experience")

        evidence = candidate.get("experience_evidence", [])

        if evidence:
            for item in evidence:
                with st.expander(item.get("title", "Evidence")):
                    st.write(item.get("evidence", ""))
        else:
            st.info("No additional experience evidence extracted.")

    with tabs[1]:
        st.subheader("Role requirements")

        requirements = job.get("requirements", [])

        if requirements:
            st.dataframe(
                [
                    {
                        "Requirement": item.get("name", ""),
                        "Importance": item.get("importance", 3),
                        "Category": item.get("category", ""),
                        "Context": item.get("context", "")
                    }
                    for item in requirements
                ],
                use_container_width=True,
                hide_index=True
            )

        st.subheader("Evidence comparison")

        for key, title in [
            ("matched", "Matched with evidence"),
            ("partial", "Partially evidenced"),
            ("missing", "Not evidenced")
        ]:
            st.markdown(f"### {title}")

            entries = match.get(key, [])

            if not entries:
                st.caption("No entries.")

            for item in entries:
                with st.expander(item.get("requirement", "Requirement")):
                    st.write(item.get("assessment", ""))

                    if item.get("candidate_evidence"):
                        st.markdown("**Candidate evidence**")
                        st.write(item["candidate_evidence"])

                    if item.get("gap_or_next_step"):
                        st.markdown("**Gap / next step**")
                        st.write(item["gap_or_next_step"])

        st.info(
            "Missing evidence does not establish that a candidate "
            "lacks the corresponding capability."
        )

    with tabs[2]:
        st.subheader("Public GitHub review")
        st.text(result.get("github_info", "No GitHub information available."))

        st.caption(
            "Public repository metadata is supplementary evidence. "
            "It cannot independently establish authorship or proficiency."
        )

    with tabs[3]:
        st.subheader("Generated technical interview questions")

        questions = result.get("interview_questions", [])

        if questions:
            for i, question in enumerate(questions, start=1):
                with st.expander(
                    f"{i}. {question.get('question', 'Question')}"
                ):
                    st.caption(
                        f"Topic: {question.get('topic', '—')} | "
                        f"Difficulty: {question.get('difficulty', '—')} | "
                        f"Type: {question.get('question_type', '—')}"
                    )

                    st.markdown("**Evaluation points**")

                    for point in question.get("evaluation_points", []):
                        st.write(f"- {point}")

                    if question.get("follow_up"):
                        st.markdown("**Follow-up**")
                        st.write(question["follow_up"])
        else:
            st.info("No interview questions were generated.")

    with tabs[4]:
        st.subheader("Candidate development recommendations")

        recommendations = result.get("recommendations", [])

        if recommendations:
            for i, item in enumerate(recommendations, start=1):
                st.markdown(f"**{i}.** {item}")
        else:
            st.info("No recommendations generated.")

        st.subheader("Strengths identified")

        for item in match.get("strengths", []):
            st.write(f"- {item}")

        st.subheader("Development priorities")

        for item in match.get("development_priorities", []):
            st.write(f"- {item}")

    with tabs[5]:
        st.subheader("Download assessment report")

        st.write(
            "Generate a PDF containing candidate evidence, "
            "role requirements, comparison, GitHub review, "
            "interview questions and recommendations."
        )

        try:
            pdf_bytes = create_assessment_pdf(result)

            st.download_button(
                "Download candidate assessment PDF",
                data=pdf_bytes,
                file_name="neurohire_assessment.pdf",
                mime="application/pdf",
                type="primary"
            )

        except Exception as exc:
            st.error(f"PDF generation failed: {exc}")

        st.caption(
            "Review the assessment for accuracy and fairness. "
            "Obtain appropriate candidate consent before processing "
            "or distributing their resume."
        )
