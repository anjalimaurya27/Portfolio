import base64
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st


# ================== PERSONAL DETAILS ==================

NAME = "Anjali Maurya"
ROLE = "Python Developer & AI/ML Enthusiast"

INTRO = (
    "I am a BCA graduate passionate about Python, "
    "Web Development, Data Science, and Artificial Intelligence. "
    "I enjoy building practical applications and learning new technologies."
)

EMAIL = "anjalimaurya.pc.er@gmail.com"
PHONE = "+91-9532823023"

GITHUB = "https://github.com/anjalimaurya27"
LINKEDIN = "https://www.linkedin.com/in/anjali-maurya-ai"

RESUME_FILE = "resume.pdf"

HERE = Path(__file__).parent


# ================== SKILLS ==================

SKILL_GROUPS = {
    "Programming Languages": [
        "Python", "PHP", "JavaScript", "SQL", "Java"
    ],

    "Web Development": [
        "Flask", "Streamlit", "HTML5", "CSS3",
        "Bootstrap"
    ],

    "Data Science & Visualization": [
        "NumPy", "Pandas", "Matplotlib", "Seaborn"
    ],

    "AI & Natural Language Processing": [
        "Machine Learning Fundamentals", "NLP",
        "NLTK", "Tokenization", "POS Tagging",
        "Lemmatization"
    ],

    "Database": [
        "MySQL", "SQLite"
    ],

    "Tools & Platforms": [
        "Git", "GitHub", "VS Code", "PyCharm",
        "Jupyter Notebook", "Anaconda", "XAMPP"
    ]
}


# ================== PROJECTS ==================

PROJECTS = {
    "Smart_Face": (
        "A web-based biometric attendance system using "
        "PHP, MySQL, JavaScript, HTML, CSS and face-api.js. "
        "Includes student registration, face identification "
        "and attendance management."
    ),

    "Flask To-Do List": (
        "A task management application built using Python, "
        "Flask and SQLite. Includes authentication, CRUD "
        "operations and Pending, Working and Done statuses."
    ),

    "BookWorm Library Management": (
        "A library management application developed using "
        "PHP and MySQL with book, student and record management."
    )
}


# ================== PAGE CONFIG ==================

st.set_page_config(
    page_title=f"{NAME} | Portfolio",
    page_icon="💻",
    layout="wide"
)


# ================== CUSTOM CSS ==================




st.html("""
<style>

/* Main Background */
.stApp {
    background:
        radial-gradient(ellipse at 30% 0%, #5b1585, transparent 45%),
        radial-gradient(ellipse at 75% 0%, #6d1d45, transparent 40%),
        #0e0216;
    color: #f3e9fa;
}

/* Header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main Container */
.block-container {
    max-width: 1100px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Text Colors */
h1, h2, h3, h4, p, label {
    color: #f3e9fa !important;
}

/* Gradient Text */
.grad {
    background: linear-gradient(90deg, #b44cff, #ff718d);
    -webkit-background-clip: text;
    color: transparent;
    font-weight: 800;
}

/* Main Heading */
.big {
    font-size: clamp(2.2rem, 6vw, 4.2rem);
    font-weight: 800;
    line-height: 1.15;
}

/* Responsive Navigation Grid: 6 columns on laptop */
/* The key is attached to the container itself, so apply grid here. */
.st-key-nav_menu {
    display: grid !important;
    grid-template-columns: repeat(6, minmax(0, 1fr)) !important;
    gap: 12px !important;
    align-items: stretch !important;
    width: 100% !important;
}

/* Keep every page link inside its own grid cell */
.st-key-nav_menu > [data-testid="stElementContainer"],
.st-key-nav_menu [data-testid="stElementContainer"] {
    width: 100% !important;
    min-width: 0 !important;
    margin: 0 !important;
}

div[data-testid="stPageLink"] {
    width: 100%;
    min-width: 0;
}

div[data-testid="stPageLink"] a {
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 100% !important;
    min-height: 58px !important;
    box-sizing: border-box !important;
    padding: 14px 10px !important;
    border: 1px solid #ffffff35 !important;
    border-radius: 14px !important;
    background: linear-gradient(135deg, #ffffff16, #a124f022) !important;
    color: #f3e9fa !important;
    font-size: 16px !important;
    font-weight: 650 !important;
    text-align: center !important;
    text-decoration: none !important;
    cursor: pointer !important;
    pointer-events: auto !important;
    touch-action: manipulation !important;
    -webkit-tap-highlight-color: transparent !important;
    transition: background-color 0.18s ease, border-color 0.18s ease !important;
}

div[data-testid="stPageLink"] a[aria-current="page"] {
    background: linear-gradient(135deg, #8d25c7, #d94d83) !important;
    border-color: #ff9bd4 !important;
    color: #ffffff !important;
}

/* Profile Photo */
.photo {
    width: min(300px, 75vw);
    aspect-ratio: 1;
    border-radius: 50%;
    margin: 25px auto;
    object-fit: cover;
    display: block;
    background: #2a1240;
    border: 3px solid #a124f0;
    box-shadow: 0 0 25px #a124f088;
}

/* Photo Placeholder */
.photo-placeholder {
    width: min(300px, 75vw);
    aspect-ratio: 1;
    border-radius: 50%;
    margin: 25px auto;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #2a1240;
    border: 3px solid #a124f0;
    color: #e9b5ff;
    font-size: 18px;
}

/* Cards */
.card {
    background: #ffffff12;
    border: 1px solid #ffffff25;
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    margin-bottom: 15px;
    min-height: 130px;
}

/* Normal Buttons */
.stButton button,
.stDownloadButton button,
.stLinkButton a {
    border-radius: 12px !important;
    min-height: 44px;
    transition: background 0.2s ease,
                border-color 0.2s ease !important;
    touch-action: manipulation;
    -webkit-tap-highlight-color: transparent;
}

/* Progress Bars */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #a124f0, #f06a70);
}

/* Links */
a {
    -webkit-tap-highlight-color: transparent;
}

/* Divider */
hr {
    border-color: #ffffff30;
}

/* Mobile Responsive */
@media screen and (max-width: 768px) {

    /* 2 navigation columns on phones and tablets */
    .st-key-nav_menu {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 10px !important;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
        padding-top: 1rem;
    }

    .big {
        font-size: 2.3rem;
    }

    div[data-testid="stPageLink"] a {
        min-height: 56px !important;
        padding: 12px 6px !important;
        font-size: 14px !important;
    }

    .card {
        padding: 16px;
        min-height: auto;
    }

    .photo,
    .photo-placeholder {
        width: min(250px, 75vw);
    }
}

/* Small Phones */
@media screen and (max-width: 380px) {
    div[data-testid="stPageLink"] a {
        font-size: 13px !important;
        padding: 10px 4px !important;
        min-height: 54px !important;
    }
}

/* Accessibility */
@media (prefers-reduced-motion: reduce) {
    * {
        transition: none !important;
        animation: none !important;
    }
}

</style>
""")





# ================== PHOTO FUNCTION ==================

def photo():

    file = HERE / "photo.jpg"

    if file.exists():

        data = base64.b64encode(
            file.read_bytes()
        ).decode()

        st.html(
            f'<img class="photo" '
            f'src="data:image/jpeg;base64,{data}">'
        )

    else:

        st.html("""
        <div class="photo-placeholder">
            Add photo.jpg
        </div>
        """)


# ================== CARD FUNCTION ==================

def card(col, title, description):

    with col:

        st.html(
            f"""
            <div class="card">
                <h3>{title}</h3>
                <p>{description}</p>
            </div>
            """
        )


# ================== HOME PAGE ==================

def home():

    left, right = st.columns(
        [3, 2],
        vertical_alignment="center"
    )

    with left:

        st.html(
            f"""
            <div class="big">
                Hi, I'm {NAME}
            </div>

            <h2 class="grad">
                {ROLE}
            </h2>

            <p>{INTRO}</p>
            """
        )

        st.write("")

        col1, col2 = st.columns(2)

        with col1:

            st.link_button(
                "GitHub Profile",
                GITHUB,
                use_container_width=True
            )

        with col2:

            st.link_button(
                "LinkedIn Profile",
                LINKEDIN,
                use_container_width=True
            )

        resume = HERE / RESUME_FILE

        if resume.exists():

            st.download_button(
                "Download Resume",
                resume.read_bytes(),
                RESUME_FILE,
                mime="application/pdf",
                type="primary"
            )

    with right:

        photo()


# ================== ABOUT PAGE ==================

def about():

    st.title("About Me")

    left, right = st.columns(
        [2, 3],
        vertical_alignment="center"
    )

    with left:

        photo()

    with right:

        st.markdown(
            """
            ## Anjali Maurya | Exploring AI & ML

            I am a BCA graduate interested in Python
            programming, web development, data science,
            and Artificial Intelligence.

            I enjoy learning new technologies and building
            practical projects to improve my programming skills.

            My current learning journey focuses on Python,
            Data Analytics, Natural Language Processing,
            and Machine Learning.
            """
        )

    st.write("")

    st.subheader("My Highlights")

    c1, c2 = st.columns(2)

    card(c1, "Education", "BCA Graduate - 2026")
    card(c2, "Interests", "Python, Data Analytics, AI & Machine Learning")

    st.write("")

    st.subheader("My Career Goal")

    st.write(
        "My goal is to grow as a Python Developer "
        "and become an AI/ML Engineer by continuously "
        "developing my technical knowledge and practical skills."
    )

    st.page_link(
        PAGES[4],
        label="Let's Connect"
    )


# ================== SKILLS PIE CHART ==================

def skill_pie(skills):

    fig, ax = plt.subplots(
        figsize=(14, 14),
        facecolor="#0e0216",
        dpi=150
    )

    values = [1] * len(skills)

    ax.pie(
        values,
        labels=skills,
        startangle=90,

        textprops={
            "color": "white",
            "fontsize": 10
        },

        wedgeprops={
            "width": 0.38,
            "edgecolor": "#0e0216"
        }
    )

    ax.set_aspect("equal")
    fig.tight_layout(pad=3)

    return fig

# ================== SKILLS PAGE ==================

def skills():

    st.title("My Technical Skills")

    st.write(
        "Technologies, programming languages "
        "and tools I have worked with or am currently learning."
    )

    # Display skill categories

    for category, items in SKILL_GROUPS.items():

        st.markdown(f"### {category}")

        st.write(" | ".join(items))

        st.write("")

    st.divider()

    st.subheader("Skills Overview")

    all_skills = [
        skill
        for items in SKILL_GROUPS.values()
        for skill in items
    ]

    left, middle, right = st.columns(
        [1, 2, 1]
    )

    with middle:

        fig = skill_pie(all_skills)

        st.pyplot(
            fig,
            use_container_width=False
        )

        plt.close(fig)


# ================== PROJECTS PAGE ==================

def projects():

    st.title("My Projects")

    st.write(
        "Here are some of my academic and personal projects."
    )

    search = st.text_input(
        "Search Projects",
        placeholder="Enter project name..."
    )

    filtered_projects = {
        name: description
        for name, description in PROJECTS.items()
        if search.lower() in name.lower()
    }

    if not filtered_projects:

        st.warning("No matching projects found.")

    else:

        project_items = list(filtered_projects.items())

        for start in range(0, len(project_items), 3):

            cols = st.columns(3)

            for col, (name, description) in zip(
                cols,
                project_items[start:start + 3]
            ):

                card(
                    col,
                    name,
                    description
                )


# ================== CONTACT PAGE ==================

def contact():

    st.title("Let's Connect")

    st.write(
        "Feel free to connect with me for professional "
        "opportunities, collaborations, and discussions "
        "about technology and development."
    )

    st.write("")

    c1, c2, c3 = st.columns(3)

    card(
        c1,
        "Email",
        EMAIL
    )

    card(
        c2,
        "Phone",
        PHONE
    )

    card(
        c3,
        "Location",
        "Gorakhpur, India"
    )

    st.write("")

    st.subheader("Connect With Me")

    left, right = st.columns(2)

    with left:

        st.link_button(
            "GitHub Profile",
            GITHUB,
            use_container_width=True
        )

    with right:

        st.link_button(
            "LinkedIn Profile",
            LINKEDIN,
            use_container_width=True
        )


# ================== RESUME PAGE ==================

def resume_page():

    st.title("My Resume")

    file = HERE / RESUME_FILE

    if file.exists():

        data = file.read_bytes()

        st.download_button(
            "Download Resume",
            data,
            RESUME_FILE,
            mime="application/pdf",
            type="primary"
        )

        st.divider()

        st.pdf(
            data,
            height=700
        )

    else:

        st.info(
            "Resume file not found. "
            "Please add resume.pdf to your project folder."
        )


# ================== NAVIGATION ==================

PAGES = [

    st.Page(
        home,
        title="Home",
        default=True
    ),

    st.Page(
        about,
        title="About"
    ),

    st.Page(
        skills,
        title="Skills"
    ),

    st.Page(
        projects,
        title="Projects"
    ),

    st.Page(
        contact,
        title="Contact"
    ),

    st.Page(
        resume_page,
        title="Resume"
    )

]


# Hidden Streamlit Navigation

current = st.navigation(
    PAGES,
    position="hidden"
)


# ================== HEADER / MAIN ==================

def menu():
    # CSS Grid controls the layout: 6 columns on laptop, 2 on mobile.
    with st.container(key="nav_menu"):
        for page in PAGES:
            st.page_link(
                page,
                label=page.title,
                width="stretch"
            )

menu()
st.write("")
st.divider()
current.run()


# ================== FOOTER ==================

st.divider()

c1, c2, c3 = st.columns(3)

with c1:

    st.html(
        f"""
        <h3 class="grad">{NAME}</h3>
        <p>{ROLE}</p>
        """
    )

with c2:

    st.html(
        f"""
        <h3>Contact</h3>
        <p>{EMAIL}</p>
        <p>{PHONE}</p>
        """
    )

with c3:

    st.html(
        f"""
        <h3>Follow Me</h3>
        <p>
            <a href="{GITHUB}" target="_blank">GitHub</a>
        </p>
        <p>
            <a href="{LINKEDIN}" target="_blank">LinkedIn</a>
        </p>
        """
    )

st.divider()

st.html(
    f"""
    <p style="text-align:center; color:#c9a9d9;">
        © {datetime.now().year} {NAME}.
        All rights reserved.
    </p>
    """
)
