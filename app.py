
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
        "Python", "PHP", "JavaScript", "SQL"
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

<<<<<<< HEAD

# ================== SKILL LEVELS ==================

=======
>>>>>>> 8b5f34f4fc5146f410c5b4739eca645f44c8e5d3
SKILL_LEVELS = {

    "Python": 75,
    "PHP": 70,
    "JavaScript": 50,
    "SQL": 70,
    "Flask": 70,
    "Streamlit": 75,
    "HTML5": 80,
    "CSS3": 75,
    "Bootstrap": 65,
    "NumPy": 65,
    "Pandas": 65,
    "Matplotlib": 60,
    "Seaborn": 55,
    "Machine Learning Fundamentals": 45,
    "NLP": 45,
    "NLTK": 50,
    "Tokenization": 60,
    "POS Tagging": 50,
    "Lemmatization": 50,
    "MySQL": 70,
    "SQLite": 60,
    "Git": 60,
    "GitHub": 65,
    "VS Code": 75,
    "PyCharm": 60,
    "Jupyter Notebook": 75,
    "Anaconda": 60,
    "XAMPP": 70
}


# ================== PROJECTS ==================

PROJECTS = {

    "Smart_Face": {

        "description": (
            "A web-based biometric attendance system using "
            "PHP, MySQL, JavaScript, HTML, CSS and face-api.js. "
            "Includes student registration, face identification "
            "and attendance management."
        ),

        "image": "smart_face.png"
    },

    "Flask To-Do List": {

        "description": (
            "A task management application built using Python, "
            "Flask and SQLite. Includes authentication, CRUD "
            "operations and Pending, Working and Done statuses."
        ),

        "image": "todo_app.png"
    },

    "BookWorm Library Management": {

        "description": (
            "A library management application developed using "
            "PHP and MySQL with book, student and record management."
        ),

        "image": "bookworm.png"
    }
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

/* ============== DEFAULT DARK THEME ============== */

:root {
    --portfolio-bg:
        radial-gradient(ellipse at 30% 0%, #5b1585, transparent 45%),
        radial-gradient(ellipse at 75% 0%, #6d1d45, transparent 40%),
        #0e0216;

    --portfolio-text: #f3e9fa;
    --portfolio-muted: #d8c8e4;
    --portfolio-card: rgba(255,255,255,.09);
    --portfolio-border: rgba(255,255,255,.22);
    --portfolio-input-bg: rgba(255,255,255,.10);
    --portfolio-input-text: #ffffff;
    --portfolio-link: #e8c4ff;
    --portfolio-divider: rgba(255,255,255,.25);
}


/* ============== LIGHT THEME ============== */

html[data-theme="light"],
body[data-theme="light"],
[data-testid="stAppViewContainer"][data-theme="light"],
.stApp[data-theme="light"] {

    --portfolio-bg:
        radial-gradient(ellipse at 20% 0%, rgba(190,130,255,.22), transparent 48%),
        radial-gradient(ellipse at 85% 5%, rgba(255,145,185,.20), transparent 42%),
        #f7f3fb;

    --portfolio-text: #281638;
    --portfolio-muted: #51445d;
    --portfolio-card: rgba(255,255,255,.88);
    --portfolio-border: rgba(77,45,94,.20);
    --portfolio-input-bg: #ffffff;
    --portfolio-input-text: #281638;
    --portfolio-link: #7130a0;
    --portfolio-divider: rgba(65,38,82,.22);
}

[data-theme="light"] {
    color-scheme: light;
}

[data-theme="dark"] {
    color-scheme: dark;
}


/* ============== GLOBAL ============== */

.stApp {
    background: var(--portfolio-bg) !important;
    color: var(--portfolio-text) !important;
    overflow-x: hidden !important;
}

[data-testid="stAppViewContainer"] {
    background: transparent !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

.block-container {
    max-width: 1100px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp p,
.stApp label,
.stApp li,
.stApp [data-testid="stMarkdownContainer"] {
    color: var(--portfolio-text);
}

.stApp small,
.stCaption,
[data-testid="stCaptionContainer"] {
    color: var(--portfolio-muted) !important;
}


/* ============== TEXT ============== */

.big {
    color: var(--portfolio-text) !important;
    font-size: clamp(2.2rem, 6vw, 4.2rem);
    font-weight: 800;
    line-height: 1.15;
    overflow-wrap: anywhere;
}

.grad {
    background: linear-gradient(90deg, #9b42ce, #dc477f);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    color: transparent !important;
    font-weight: 800;
}


/* ============== NAVIGATION ============== */

.st-key-nav_menu {
    display: grid !important;
    grid-template-columns: repeat(6, minmax(0,1fr)) !important;
    gap: 12px !important;
    width: 100% !important;
    align-items: stretch !important;
}

.st-key-nav_menu > [data-testid="stElementContainer"],
.st-key-nav_menu [data-testid="stElementContainer"] {
    width: 100% !important;
    min-width: 0 !important;
    margin: 0 !important;
}

.st-key-nav_menu [data-testid="stPageLink"] {
    width: 100% !important;
    min-width: 0 !important;
}

.st-key-nav_menu [data-testid="stPageLink"] a {
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-sizing: border-box !important;
    width: 100% !important;
    min-height: 56px !important;
    padding: 12px 9px !important;
    border: 1px solid var(--portfolio-border) !important;
    border-radius: 14px !important;
    background: linear-gradient(135deg, rgba(255,255,255,.14), rgba(161,36,240,.15)) !important;
    color: var(--portfolio-text) !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    text-align: center !important;
    text-decoration: none !important;
    touch-action: manipulation !important;
    -webkit-tap-highlight-color: transparent !important;
}

.st-key-nav_menu [data-testid="stPageLink"] a[aria-current="page"] {
    background: linear-gradient(135deg,#8d25c7,#d94d83) !important;
    color: #ffffff !important;
}


/* ============== BUTTONS ============== */

[data-testid="stLinkButton"] a,
[data-testid="stDownloadButton"] button,
[data-testid="stButton"] button {

    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-sizing: border-box !important;
    min-height: 48px !important;
    border: 1px solid rgba(255,255,255,.28) !important;
    border-radius: 13px !important;
    background: linear-gradient(135deg,#7025a5,#c52e70) !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    opacity: 1 !important;
    text-decoration: none !important;
    touch-action: manipulation !important;
}

[data-testid="stLinkButton"] a *,
[data-testid="stDownloadButton"] button *,
[data-testid="stButton"] button * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}


/* ============== PHOTO ============== */

.photo,
.photo-placeholder {

    width: min(500px, 99%);
    aspect-ratio: 1;
    border-radius: 50%;
    margin: 25px auto;
    display: block;
    object-fit: cover;
    background: #2a1240;
    border: 3px solid #a124f0;
    box-shadow: 0 0 25px #a124f088;
    transition: transform .35s ease, box-shadow .35s ease;
}

.photo-placeholder {
    display: flex;
    align-items: center;
    justify-content: center;
    color: #e9b5ff !important;
    font-size: 18px;
}


/* ============== CARDS ============== */

.card {

    background: var(--portfolio-card);
    border: 1px solid var(--portfolio-border);
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    margin-bottom: 15px;
    min-height: 130px;
    overflow-wrap: anywhere;
    box-shadow: 0 8px 24px rgba(30,10,45,.08);
    transition: transform .28s ease, box-shadow .28s ease;
}

.card h3 {
    color: var(--portfolio-text) !important;
}

.card p {
    color: var(--portfolio-muted) !important;
}


/* ============== PROJECT IMAGES ============== */

[data-testid="stImage"] img {

    width: 100%;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    border-radius: 15px;
    border: 1px solid var(--portfolio-border);
    transition: transform .3s ease, box-shadow .3s ease;
}


/* ============== INPUTS / LINKS ============== */

.stTextInput input,
.stTextArea textarea,
.stSelectbox [data-baseweb="select"] {

    background: var(--portfolio-input-bg) !important;
    color: var(--portfolio-input-text) !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: var(--portfolio-muted) !important;
}

.stApp a {
    color: var(--portfolio-link);
    -webkit-tap-highlight-color: transparent;
}

hr {
    border-color: var(--portfolio-divider) !important;
}

.stProgress > div > div > div {
    background: linear-gradient(90deg,#a124f0,#f06a70);
}


/* ============== HOVER EFFECTS ============== */

@media (hover:hover) and (pointer:fine) {

    .st-key-nav_menu [data-testid="stPageLink"] a:hover {
        transform: translateY(-5px);
        background: linear-gradient(135deg,#8d25c7,#d94d83) !important;
        color: #ffffff !important;
        box-shadow: 0 9px 22px rgba(161,36,240,.28);
    }

    .card:hover {
        transform: translateY(-7px);
        border-color: #b85bd8;
        box-shadow: 0 12px 28px rgba(110,40,145,.18);
    }

    .photo:hover,
    .photo-placeholder:hover {
        transform: translateY(-7px) scale(1.045) rotate(1deg);
        border-color: #ff8bd5;
        box-shadow: 0 14px 36px #b44cff88;
    }

    [data-testid="stImage"] img:hover {
        transform: scale(1.035);
        box-shadow: 0 10px 25px rgba(161,36,240,.3);
    }

    [data-testid="stLinkButton"] a:hover,
    [data-testid="stDownloadButton"] button:hover,
    [data-testid="stButton"] button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 18px rgba(161,36,240,.28);
    }
}


/* ============== MOBILE ============== */

@media screen and (max-width:768px) {

    .st-key-nav_menu {
        grid-template-columns: repeat(2,minmax(0,1fr)) !important;
        gap:10px !important;
    }

    .block-container {
        padding: 1rem .9rem 2rem !important;
    }

    .big {
        font-size: clamp(2rem,8vw,2.6rem);
    }

    .st-key-nav_menu [data-testid="stPageLink"] a {
        min-height:54px !important;
        padding:11px 6px !important;
        font-size:14px !important;
    }

    .card {
        padding:16px;
        min-height:auto;
    }

    .photo,
    .photo-placeholder {
        width:min(280px,78vw);
    }
}

@media screen and (max-width:640px) {

    .stHorizontalBlock {
        flex-wrap:wrap !important;
        gap:1rem !important;
    }

    .stHorizontalBlock > [data-testid="column"] {
        flex:1 1 100% !important;
        width:100% !important;
        min-width:100% !important;
    }

    .photo,
    .photo-placeholder {
        margin:16px auto;
    }
}

@media screen and (max-width:380px) {

    .st-key-nav_menu [data-testid="stPageLink"] a {
        font-size:13px !important;
        padding:10px 4px !important;
        min-height:52px !important;
    }

    .block-container {
        padding-left:.75rem !important;
        padding-right:.75rem !important;
    }
}

@media (prefers-reduced-motion:reduce) {

    *,
    *::before,
    *::after {
        transition-duration:.01ms !important;
        animation-duration:.01ms !important;
        scroll-behavior:auto !important;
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

    card(
        c2,
        "Interests",
        "Python, Data Analytics, AI & Machine Learning"
    )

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


<<<<<<< HEAD
# ================== SKILL PIE CHART ==================
=======
# ============ MATPLOTLIB PIE CHART ============
>>>>>>> 8b5f34f4fc5146f410c5b4739eca645f44c8e5d3

def skill_pie(skills):

    fig, ax = plt.subplots(
        figsize=(7, 7),
        facecolor="#21102e",
        dpi=120
    )

    values = [1] * len(skills)

    ax.pie(
        values,
        labels=skills,
        startangle=90,
        textprops={
            "color": "white",
            "fontsize": 9
        },
        wedgeprops={
            "width": 0.38,
            "edgecolor": "#21102e"
        }
    )

    ax.set_aspect("equal")
    fig.tight_layout()

    return fig


# ================== SKILLS PAGE ==================

def skills():

    st.title("My Technical Skills")

    st.write(
        "My current skill levels across programming, "
        "web development, data science, AI/ML, "
        "databases, and development tools."
    )

    st.caption(
        "Progress bars show my self-assessed learning level."
    )

    for category, items in SKILL_GROUPS.items():

        st.markdown(f"### {category}")

        for skill in items:

            percentage = SKILL_LEVELS.get(skill, 0)

            label_col, percent_col = st.columns([5, 1])

            with label_col:

                st.write(f"**{skill}**")

            with percent_col:

                st.markdown(
                    f"<div style='text-align:right; font-weight:700;'>"
                    f"{percentage}%</div>",
                    unsafe_allow_html=True
                )

            st.progress(percentage / 100)

        st.write("")

    st.divider()

    st.subheader("Skills Overview")

    all_skills = [
        skill
        for items in SKILL_GROUPS.values()
        for skill in items
    ]

    left, middle, right = st.columns([1, 2, 1])

    with middle:

        fig = skill_pie(all_skills)

        st.pyplot(
            fig,
            use_container_width=True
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

        name: details

        for name, details in PROJECTS.items()

        if search.lower() in name.lower()
    }

    if not filtered_projects:

        st.warning("No matching projects found.")

    else:

        project_items = list(filtered_projects.items())

        for start in range(0, len(project_items), 3):

            cols = st.columns(3)

            for col, (name, details) in zip(
                cols,
                project_items[start:start + 3]
            ):

                with col:

                    # 1. PROJECT HEADING

                    st.subheader(name)

                    # 2. PROJECT IMAGE

                    image_path = (
                        HERE / "project_images" / details["image"]
                    )

                    if image_path.exists():

                        st.image(
                            str(image_path),
                            use_container_width=True
                        )

                    else:

                        st.info(
                            f"Image not found: {details['image']}"
                        )

                    # 3. PROJECT DESCRIPTION

                    st.write(details["description"])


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

    card(c1, "Email", EMAIL)

    card(c2, "Phone", PHONE)

    card(c3, "Location", "Gorakhpur, India")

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


# ================== HIDDEN NAVIGATION ==================

current = st.navigation(
    PAGES,
    position="hidden"
)


# ================== HEADER / MAIN ==================

def menu():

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
