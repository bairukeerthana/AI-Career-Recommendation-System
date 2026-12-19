import streamlit as st

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Career Recommendation System",
    page_icon="🎯",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg, #eef2ff, #f5f3ff, #e0f2fe
    );
    color: #1e293b;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #312e81, #1e1b4b);
}

[data-testid="stSidebar"] * {
    color: white;
}

.hero {
    background: linear-gradient(120deg, #4338ca, #7c3aed, #2563eb);
    padding: 35px 25px;
    border-radius: 20px;
    text-align: center;
    color: white;
    box-shadow: 0 8px 25px rgba(67, 56, 202, 0.25);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    margin: 0;
}

.hero p {
    color: #e0e7ff;
    font-size: 18px;
}

[data-testid="stForm"] {
    background: white;
    border: 1px solid #ddd6fe;
    border-radius: 18px;
    padding: 25px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.08);
}

[data-testid="stForm"] label {
    color: #1e293b;
}

.stFormSubmitButton button,
.stDownloadButton button {
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 22px;
    font-weight: bold;
}

.stFormSubmitButton button:hover,
.stDownloadButton button:hover {
    background: #4338ca;
    color: white;
}

.best-card {
    background: linear-gradient(120deg, #dcfce7, #bbf7d0);
    border-left: 6px solid #16a34a;
    padding: 22px;
    border-radius: 15px;
    margin: 15px 0;
    color: #14532d;
}

.best-card h2 {
    color: #166534;
}

.career-card {
    background: white;
    border: 1px solid #ddd6fe;
    border-left: 5px solid #6366f1;
    padding: 22px;
    border-radius: 15px;
    margin: 15px 0;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    color: #334155;
}

.career-card h3 {
    color: #4338ca;
    margin: 0;
}

.progress-container {
    background: #e2e8f0;
    height: 12px;
    border-radius: 10px;
    overflow: hidden;
    margin: 12px 0;
}

.progress-fill {
    background: linear-gradient(90deg, #6366f1, #a855f7);
    height: 100%;
    border-radius: 10px;
}

.skill-tag {
    display: inline-block;
    background: #dcfce7;
    color: #166534;
    padding: 5px 12px;
    border-radius: 20px;
    margin: 4px;
    font-size: 14px;
}

.missing-tag {
    display: inline-block;
    background: #ffedd5;
    color: #9a3412;
    padding: 5px 12px;
    border-radius: 20px;
    margin: 4px;
    font-size: 14px;
}

.roadmap-card {
    background: white;
    border-left: 5px solid #8b5cf6;
    border-radius: 12px;
    padding: 15px;
    margin: 10px 0;
    color: #334155;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
    margin-top: 30px;
    border-top: 1px solid #cbd5e1;
}
</style>
""", unsafe_allow_html=True)


# ---------------- CAREER DATASET ----------------

CAREERS = {

    "AI/ML Engineer": [
        "python", "artificial intelligence", "machine learning",
        "deep learning", "statistics", "numpy", "pandas",
        "nlp", "pytorch", "tensorflow", "scikit-learn",
        "neural networks", "feature engineering",
        "data preprocessing", "model evaluation",
        "supervised learning", "unsupervised learning",
        "reinforcement learning", "regression",
        "classification", "clustering"
    ],

    "Generative AI Engineer": [
        "python", "artificial intelligence",
        "machine learning", "deep learning",
        "generative ai", "large language models",
        "prompt engineering", "ai agents",
        "transformers", "rag", "langchain",
        "vector databases", "pytorch", "tensorflow",
        "nlp", "neural networks"
    ],

    "NLP Engineer": [
        "python", "artificial intelligence",
        "machine learning", "deep learning",
        "nlp", "text preprocessing",
        "sentiment analysis", "tokenization",
        "transformers", "spacy", "nltk",
        "hugging face", "pytorch", "tensorflow",
        "neural networks", "large language models"
    ],

    "Computer Vision Engineer": [
        "python", "artificial intelligence",
        "machine learning", "deep learning",
        "computer vision", "image processing",
        "opencv", "cnn", "object detection",
        "image classification", "image segmentation",
        "pytorch", "tensorflow", "neural networks",
        "numpy", "yolo"
    ],

    "Data Scientist": [
        "python", "statistics", "machine learning",
        "pandas", "numpy", "sql", "data analysis",
        "visualization", "scikit-learn",
        "feature engineering", "data preprocessing",
        "regression", "classification", "clustering",
        "model evaluation"
    ],

    "Data Analyst": [
        "excel", "sql", "data analysis",
        "visualization", "power bi", "statistics",
        "python", "tableau"
    ],

    "Python Developer": [
        "python", "django", "flask", "apis",
        "sql", "git", "html", "javascript"
    ],

    "Web Developer": [
        "html", "css", "javascript", "react",
        "node.js", "git", "apis", "sql"
    ],

    "Business Analyst": [
        "excel", "communication", "business analysis",
        "sql", "documentation", "visualization",
        "power bi"
    ],

    "Cloud Engineer": [
        "linux", "aws", "azure", "docker",
        "kubernetes", "networking", "python", "git"
    ],

    "Software Engineer": [
        "java", "python", "c++", "data structures",
        "algorithms", "git", "sql", "testing"
    ],

    "UI/UX Designer": [
        "figma", "wireframing", "prototyping",
        "user research", "design", "communication"
    ],

    "Database Developer": [
        "sql", "mysql", "postgresql",
        "database design", "python", "data modeling"
    ]
}


# ---------------- CAREER ICONS ----------------

CAREER_ICONS = {
    "AI/ML Engineer": "🤖",
    "Generative AI Engineer": "🧠",
    "NLP Engineer": "💬",
    "Computer Vision Engineer": "👁️",
    "Data Scientist": "🔬",
    "Data Analyst": "📊",
    "Python Developer": "🐍",
    "Web Developer": "🌐",
    "Business Analyst": "💼",
    "Cloud Engineer": "☁️",
    "Software Engineer": "💻",
    "UI/UX Designer": "🎨",
    "Database Developer": "🗄️"
}


# ---------------- SKILL NORMALIZATION ----------------

def normalize(value):
    value = " ".join(value.strip().lower().split())

    aliases = {
        "ai": "artificial intelligence",
        "ml": "machine learning",
        "dl": "deep learning",
        "gen ai": "generative ai",
        "genai": "generative ai",
        "natural language processing": "nlp",
        "llm": "large language models",
        "llms": "large language models",
        "sklearn": "scikit-learn",
        "scikit learn": "scikit-learn",
        "neural network": "neural networks",
        "ai agent": "ai agents",
        "transformer": "transformers",
        "computer-vision": "computer vision",
        "convolutional neural networks": "cnn",
        "convolutional neural network": "cnn",
        "opencv-python": "opencv"
    }

    return aliases.get(value, value)


# ---------------- SKILL DISPLAY NAMES ----------------

def display_name(skill):
    names = {
        "sql": "SQL",
        "mysql": "MySQL",
        "postgresql": "PostgreSQL",
        "python": "Python",
        "numpy": "NumPy",
        "pandas": "Pandas",
        "nlp": "NLP",
        "html": "HTML",
        "css": "CSS",
        "apis": "APIs",
        "power bi": "Power BI",
        "aws": "AWS",
        "azure": "Azure",
        "javascript": "JavaScript",
        "node.js": "Node.js",
        "pytorch": "PyTorch",
        "tensorflow": "TensorFlow",
        "git": "Git",
        "c++": "C++",
        "generative ai": "Generative AI",
        "artificial intelligence": "Artificial Intelligence",
        "ai agents": "AI Agents",
        "large language models": "Large Language Models (LLMs)",
        "rag": "RAG",
        "cnn": "CNN",
        "opencv": "OpenCV",
        "spacy": "spaCy",
        "nltk": "NLTK",
        "hugging face": "Hugging Face",
        "langchain": "LangChain",
        "yolo": "YOLO",
        "scikit-learn": "Scikit-learn"
    }

    return names.get(skill, skill.title())


# ---------------- RECOMMENDATION FUNCTION ----------------

def recommend(skills):
    results = []

    for career, required in CAREERS.items():

        matched = [
            skill for skill in required
            if skill in skills
        ]

        missing = [
            skill for skill in required
            if skill not in skills
        ]

        score = round(
            100 * len(matched) / len(required)
        )

        results.append(
            (career, score, matched, missing)
        )

    return sorted(
        results,
        key=lambda x: (-x[1], x[0])
    )


# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="hero">'
    '<h1>🎯 AI Career Recommendation System</h1>'
    '<p>Discover your ideal career path based on your skills.</p>'
    '</div>',
    unsafe_allow_html=True
)

st.caption(
    "Recommendations use skill matching. "
    "Scores represent skill coverage, not hiring probability."
)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("⚙️ Settings")

    st.markdown("---")

    st.subheader("🎯 Recommendation Settings")

    top_n = st.slider(
        "Number of recommendations",
        min_value=1,
        max_value=len(CAREERS),
        value=5
    )

    st.markdown("---")

    st.subheader("📌 How to Use")

    st.write("1. Enter your name.")
    st.write("2. Select your education.")
    st.write("3. Enter your skills.")
    st.write("4. Click Recommend Careers.")
    st.write("5. View your career roadmap.")

    st.markdown("---")

    st.subheader("📚 Available Careers")

    st.write(f"Total career paths: {len(CAREERS)}")

    with st.expander("View all career paths"):
        for career in CAREERS:
            st.write(f"{CAREER_ICONS[career]} {career}")

    st.markdown("---")

    st.info(
        "No API key or internet required after installation."
    )


# ---------------- STUDENT PROFILE ----------------

with st.form("profile"):

    st.subheader("👤 Student Profile")

    name = st.text_input(
        "Enter your name (optional)",
        placeholder="Enter your name"
    )

    education = st.selectbox(
        "Select your education",
        [
            "BTech",
            "Diploma",
            "Degree",
            "Postgraduate",
            "Other"
        ]
    )

    raw = st.text_area(
        "Enter your skills separated by commas",
        placeholder=(
            "Python, AI, ML, Deep Learning, "
            "Pandas, NumPy, NLP, TensorFlow"
        ),
        height=120
    )

    submitted = st.form_submit_button(
        "🚀 Recommend Careers",
        use_container_width=True
    )


# ---------------- DISPLAY RECOMMENDATIONS ----------------

if submitted:

    skills = {
        normalize(s)
        for s in raw.split(",")
        if s.strip()
    }

    if not skills:

        st.warning("⚠️ Enter at least one skill.")

    else:

        results = recommend(skills)

        st.markdown("---")

        st.subheader("📊 Career Recommendations")

        if name.strip():
            st.write(f"Profile: {name.strip()} | {education}")

        if results[0][1] == 0:

            st.warning(
                "No matching skills found. Try common skills "
                "such as Python, AI, ML, SQL or Excel."
            )

        else:

            best = results[0]

            # ---------------- BEST CAREER ----------------

            best_html = (
                '<div class="best-card">'
                '<p>🏆 Best Matching Career</p>'
                f'<h2>{CAREER_ICONS[best[0]]} {best[0]}</h2>'
                f'<h3>{best[1]}% Skill Coverage</h3>'
                '</div>'
            )

            st.markdown(
                best_html,
                unsafe_allow_html=True
            )

            # ---------------- CAREER CARDS ----------------

            for rank, item in enumerate(results[:top_n], 1):

                career, score, matched, missing = item

                icon = CAREER_ICONS.get(career, "💼")

                matched_html = "".join(
                    f'<span class="skill-tag">'
                    f'{display_name(s)}</span>'
                    for s in matched
                ) or "None"

                missing_html = "".join(
                    f'<span class="missing-tag">'
                    f'{display_name(s)}</span>'
                    for s in missing
                ) or "All listed skills matched"

                card_html = (
                    '<div class="career-card">'
                    f'<h3>{rank}. {icon} {career}</h3>'
                    f'<p><b>Skill Match: {score}%</b></p>'
                    '<div class="progress-container">'
                    f'<div class="progress-fill" '
                    f'style="width: {score}%;">'
                    '</div>'
                    '</div>'
                    '<p><b>✅ Matched Skills</b></p>'
                    f'{matched_html}'
                    '<p><b>📚 Skills to Learn</b></p>'
                    f'{missing_html}'
                    '</div>'
                )

                st.markdown(
                    card_html,
                    unsafe_allow_html=True
                )

            # ---------------- LEARNING ROADMAP ----------------

            st.markdown("---")

            st.subheader("📚 Suggested Learning Roadmap")

            st.write(
                f"Follow these steps to improve your "
                f"skills for **{best[0]}**."
            )

            if best[3]:

                for i, skill in enumerate(best[3], 1):

                    roadmap_html = (
                        '<div class="roadmap-card">'
                        f'<b>Step {i}:</b> '
                        f'Learn and practice '
                        f'{display_name(skill)}.'
                        '</div>'
                    )

                    st.markdown(
                        roadmap_html,
                        unsafe_allow_html=True
                    )

            else:

                st.success(
                    "You have matched all the listed skills "
                    "for this career."
                )

            # ---------------- DOWNLOAD REPORT ----------------

            st.markdown("---")

            st.subheader("📥 Download Career Report")

            report = [
                "AI CAREER RECOMMENDATION SYSTEM",
                "================================",
                "",
                f"Student Name: {name.strip() or 'Student'}",
                f"Education: {education}",
                "",
                f"Best Career: {best[0]}",
                f"Skill Coverage: {best[1]}%",
                "",
                "CAREER RECOMMENDATIONS",
                "----------------------"
            ]

            for career, score, matched, missing in results[:top_n]:

                report.extend([
                    f"Career: {career}",
                    f"Match Score: {score}%",
                    "Matched Skills: " + (
                        ", ".join(display_name(s) for s in matched)
                        or "None"
                    ),
                    "Skills to Learn: " + (
                        ", ".join(display_name(s) for s in missing)
                        or "None"
                    ),
                    ""
                ])

            report.extend([
                "SUGGESTED LEARNING ROADMAP",
                "--------------------------"
            ])

            for i, skill in enumerate(best[3], 1):

                report.append(
                    f"Step {i}: Learn and practice "
                    f"{display_name(skill)}."
                )

            st.download_button(
                label="📥 Download Career Report",
                data="\n".join(report),
                file_name="career_report.txt",
                mime="text/plain",
                use_container_width=True
            )


# ---------------- FOOTER ----------------

st.markdown(
    '<div class="footer">'
    '🎯 AI Career Recommendation System'
    '<br>'
    'Developed using Python & Streamlit'
    '</div>',
    unsafe_allow_html=True
)