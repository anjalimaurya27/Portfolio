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

/* ==============================
   MAIN BACKGROUND
============================== */

.stApp {
    background:
        radial-gradient(ellipse at 30% 0%, #5b1585, transparent 45%),
        radial-gradient(ellipse at 75% 0%, #6d1d45, transparent 40%),
        #0e0216;
    color: #f3e9fa;
}

/* STREAMLIT HEADER */
header[data-testid="stHeader"] {
    background: transparent;
}

/* MAIN CONTAINER */
.block-container {
    max-width: 1100px;
    padding: 1.5rem 2rem 2rem;
}

/* TEXT COLORS */
h1, h2, h3, h4, p, label {
    color: #f3e9fa !important;
}

/* GRADIENT TEXT */
.grad {
    background: linear-gradient(90deg, #b44cff, #ff718d);
    -webkit-background-clip: text;
    color: transparent;
    font-weight: 800;
}

/* MAIN HEADING */
.big {
    font-size: clamp(2.5rem, 6vw, 4.2rem);
    font-weight: 800;
    line-height: 1.15;
}

/* ==============================
   NAVIGATION BUTTONS
============================== */

div[data-testid="stPageLink"] {
    position: relative !important;
    z-index: 5 !important;
    pointer-events: auto !important;
    overflow: visible !important;
    margin: 5px 0;
}

div[data-testid="stPageLink"] a {
    position: relative !important;
    z-index: 6 !important;

    display: flex;
    align-items: center;
    justify-content: center;

    width: 100%;
    min-height: 46px;

    background: #ffffff10;
    border: 1px solid #ffffff30;
    border-radius: 12px;

    padding: 12px 18px;

    cursor: pointer !important;
    pointer-events: auto !important;
    touch-action: manipulation;

    transition:
        background 0.3s ease,
        border-color 0.3s ease,
        transform 0.3s ease,
        box-shadow 0.3s ease;
}

/* NAVIGATION HOVER */
div[data-testid="stPageLink"] a:hover {
    background: linear-gradient(135deg, #a124f0, #f06a70) !important;
    border-color: #ff8bd1 !important;
    color: white !important;

    box-shadow:
        0 8px 25px #a124f099,
        0 0 18px #f06a7066;
}

/* DESKTOP ANIMATIONS */
@media (hover: hover) and (pointer: fine) {
    div[data-testid="stPageLink"] a:hover {
        transform: translateY(-5px) scale(1.04);
    }
}

/* MOBILE TOUCH EFFECT */
@media (hover: none) and (pointer: coarse) {
    div[data-testid="stPageLink"] a:active {
        background: linear-gradient(135deg, #a124f0, #f06a70) !important;
        transform: scale(0.97);
        border-color: #ff8bd1;
    }
}

/* ==============================
   PROFILE PHOTO
============================== */

.photo {
    width: min(300px, 75vw);
    aspect-ratio: 1;
    border-radius: 50%;
    margin: 25px auto;

    object-fit: cover;
    display: block;

    background: #2a1240;
    border: 3px solid #a124f0;

    box-shadow: 0 0 35px #a124f088;

    transition: all 0.4s ease;
    cursor: pointer;
}

/* PHOTO HOVER */
@media (hover: hover) and (pointer: fine) {
    .photo:hover {
        transform: translateY(-10px) scale(1.05) rotate(2deg);
        border-color: #ff78c8;

        box-shadow:
            0 0 25px #f06a70,
            0 0 55px #a124f0,
            0 0 85px #a124f066;
    }
}

/* PHOTO PLACEHOLDER */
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

    transition: all 0.4s ease;
}

/* ==============================
   CARDS
============================== */

.card {
    background: #ffffff12;
    border: 1px solid #ffffff25;
    border-radius: 18px;

    padding: 22px;
    text-align: center;

    margin-bottom: 15px;
    min-height: 130px;

    transition: all 0.35s ease;
}

/* CARD HOVER */
@media (hover: hover) and (pointer: fine) {
    .card:hover {
        transform: translateY(-7px) scale(1.03);
        background: #a124f044;
        border-color: #e879ff;

        box-shadow:
            0 10px 28px #a124f088,
            0 0 15px #f06a7055;
    }
}

/* ==============================
   NORMAL BUTTONS
============================== */

.stButton button,
.stDownloadButton button,
.stLinkButton a {
    min-height: 44px;
    border-radius: 12px !important;

    touch-action: manipulation;
    transition: all 0.3s ease !important;
}

/* BUTTON HOVER */
@media (hover: hover) and (pointer: fine) {
    .stButton button:hover,
    .stDownloadButton button:hover,
    .stLinkButton a:hover {
        transform: translateY(-4px) scale(1.03);

        background: linear-gradient(135deg, #a124f0, #f06a70) !important;
        border-color: #ff8bd1 !important;

        box-shadow: 0 7px 22px #a124f099;
    }
}

/* MOBILE BUTTON PRESS */
@media (hover: none) and (pointer: coarse) {
    .stButton button:active,
    .stDownloadButton button:active,
    .stLinkButton a:active {
        transform: scale(0.97);
        background: #a124f0 !important;
    }
}

/* ==============================
   PROGRESS BARS
============================== */

.stProgress > div > div > div {
    background: linear-gradient(90deg, #a124f0, #f06a70);
}

/* ==============================
   LINKS
============================== */

a {
    transition: color 0.3s ease;
}

a:hover {
    color: #ff85ce !important;
}

/* ==============================
   DIVIDER
============================== */

hr {
    border-color: #ffffff30;
}

/* ==============================
   TABLET RESPONSIVE
============================== */

@media (max-width: 900px) {
    .block-container {
        padding-left: 1.5rem;
        padding-right: 1.5rem;
    }
}

/* ==============================
   MOBILE RESPONSIVE
============================== */

@media (max-width: 600px) {

    .block-container {
        padding: 1rem 0.8rem 2rem;
    }

    .big {
        font-size: clamp(2rem, 9vw, 3rem);
    }

    div[data-testid="stPageLink"] a {
        padding: 11px 10px;
        font-size: 14px;
        min-height: 46px;
    }

    .photo,
    .photo-placeholder {
        width: min(250px, 70vw);
    }

    .card {
        padding: 17px;
        min-height: auto;
    }
}

/* ==============================
   REDUCED MOTION ACCESSIBILITY
============================== */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        transition-duration: 0.01ms !important;
        animation-duration: 0.01ms !important;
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
        figsize=(3.2, 3.2),
        facecolor="#0e0216"
    )

    values = [1] * len(skills)

    ax.pie(
        values,
        labels=skills,
        startangle=90,

        textprops={
            "color": "white",
            "fontsize": 5
        },

        wedgeprops={
            "width": 0.38,
            "edgecolor": "#0e0216"
        }
    )

    ax.set_aspect("equal")

    fig.tight_layout()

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


# ================== MENU ==================

def menu():

    with st.container(
        horizontal=True,
        horizontal_alignment="center",
        gap="medium"
    ):

        for page in PAGES:

            st.page_link(
                page,
                label=page.title,
                width="content"
            )


# ================== HEADER / MAIN ==================

# No extra name or </> heading here.

menu()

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
