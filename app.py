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

/* ================== GLOBAL THEME ================== */
.stApp {
    background:
        radial-gradient(ellipse at 30% 0%, #5b1585, transparent 45%),
        radial-gradient(ellipse at 75% 0%, #6d1d45, transparent 40%),
        #0e0216;
    color: #f3e9fa;
    overflow-x: hidden;
}

header[data-testid="stHeader"] { background: transparent; }
.block-container {
    max-width: 1100px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3, h4, p, label { color: #f3e9fa !important; }
.grad {
    background: linear-gradient(90deg, #b44cff, #ff718d);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    font-weight: 800;
}
.big {
    font-size: clamp(2.2rem, 6vw, 4.2rem);
    font-weight: 800;
    line-height: 1.15;
    overflow-wrap: anywhere;
}

/* ================== PREMIUM RESPONSIVE NAVIGATION ================== */
.st-key-nav_menu {
    display: grid !important;
    grid-template-columns: repeat(6, minmax(0, 1fr)) !important;
    gap: 10px !important;
    align-items: stretch !important;
    width: 100% !important;
    box-sizing: border-box !important;
    padding: 13px !important;
    margin: 0 0 18px 0 !important;
    border: 1px solid #c77dff55 !important;
    border-radius: 22px !important;
    background:
        linear-gradient(135deg, #ffffff13, #8d25c722 52%, #d94d8318),
        rgba(23, 7, 35, .82) !important;
    box-shadow: 0 12px 34px #00000038,
                inset 0 1px 0 #ffffff20,
                0 0 22px #a124f018 !important;
    backdrop-filter: blur(14px) !important;
    -webkit-backdrop-filter: blur(14px) !important;
}
.st-key-nav_menu > [data-testid="stElementContainer"],
.st-key-nav_menu [data-testid="stElementContainer"] {
    width: 100% !important;
    min-width: 0 !important;
    margin: 0 !important;
}
.st-key-nav_menu div[data-testid="stPageLink"] {
    width: 100% !important;
    min-width: 0 !important;
}
.st-key-nav_menu div[data-testid="stPageLink"] a {
    position: relative !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 100% !important;
    min-width: 0 !important;
    min-height: 54px !important;
    box-sizing: border-box !important;
    padding: 12px 8px !important;
    border: 1px solid #d8b5f044 !important;
    border-radius: 14px !important;
    background: linear-gradient(145deg, #ffffff17, #a124f022) !important;
    color: #f8edff !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: .2px !important;
    text-align: center !important;
    text-decoration: none !important;
    overflow-wrap: anywhere !important;
    cursor: pointer !important;
    pointer-events: auto !important;
    touch-action: manipulation !important;
    -webkit-tap-highlight-color: transparent !important;
    transition: transform .22s ease, box-shadow .22s ease,
                background .22s ease, border-color .22s ease !important;
}
.st-key-nav_menu div[data-testid="stPageLink"] a[aria-current="page"] {
    background: linear-gradient(120deg, #8d25c7, #bd3da6 55%, #e65d89) !important;
    border-color: #ffc0e5 !important;
    color: #ffffff !important;
    box-shadow: 0 6px 18px #b13bd755,
                inset 0 1px 0 #ffffff40 !important;
}
.st-key-nav_menu div[data-testid="stPageLink"] a:focus-visible {
    outline: 2px solid #ffb4e2 !important;
    outline-offset: 3px !important;
}


@media (hover: none), (pointer: coarse) {
    .st-key-nav_menu div[data-testid="stPageLink"] a:hover {
        transform: none !important;
    }
    .st-key-nav_menu div[data-testid="stPageLink"] a:active {
        transform: scale(.97) !important;
        background: linear-gradient(120deg, #8d25c7, #d94d83) !important;
    }
}

/* ================== PHOTO ================== */
.photo, .photo-placeholder {
    width: min(300px, 75vw);
    aspect-ratio: 1;
    border-radius: 50%;
    margin: 25px auto;
    display: block;
    object-fit: cover;
    background: #2a1240;
    border: 3px solid #a124f0;
    box-shadow: 0 0 25px #a124f088;
    transition: transform .35s ease, box-shadow .35s ease,
                border-color .35s ease, filter .35s ease;
    transform: translateZ(0);
    -webkit-transform: translateZ(0);
}
.photo-placeholder {
    display: flex;
    align-items: center;
    justify-content: center;
    color: #e9b5ff;
    font-size: 18px;
}

/* ================== HOVER / TRANSLATE CARDS ================== */
.card {
    background: #ffffff12;
    border: 1px solid #ffffff25;
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    margin-bottom: 15px;
    min-height: 130px;
    overflow-wrap: anywhere;
    transition: transform .28s ease, box-shadow .28s ease,
                border-color .28s ease, background .28s ease;
}

/* Hover effects only on devices that genuinely support hover (laptops/desktops). */
@media (hover: hover) and (pointer: fine) {
    .st-key-nav_menu div[data-testid="stPageLink"] a:hover {
        transform: translateY(-5px);
        background: linear-gradient(135deg, #8d25c7, #d94d83) !important;
        border-color: #ff9bd4 !important;
        box-shadow: 0 9px 22px #a124f055;
    }
    .card:hover {
        transform: translateY(-7px);
        border-color: #c76bff;
        background: #ffffff1c;
        box-shadow: 0 12px 28px #a124f044;
    }
    .photo:hover, .photo-placeholder:hover {
        transform: translateY(-7px) scale(1.045) rotate(1deg);
        border-color: #ff8bd5;
        box-shadow: 0 14px 36px #b44cff88, 0 0 18px #ff718d66;
        filter: brightness(1.08);
    }
    .stButton button:hover,
    .stDownloadButton button:hover,
    .stLinkButton a:hover {
        transform: translateY(-3px);
        border-color: #ff9bd4 !important;
        box-shadow: 0 8px 18px #a124f044;
    }
}

/* Buttons remain easy to tap; no hover dependency on touch screens. */
.stButton button,
.stDownloadButton button,
.stLinkButton a {
    border-radius: 12px !important;
    min-height: 48px !important;
    touch-action: manipulation !important;
    -webkit-tap-highlight-color: transparent !important;
    transition: transform .18s ease, box-shadow .18s ease,
                border-color .18s ease !important;
}
.stButton button:active,
.stDownloadButton button:active,
.stLinkButton a:active,
.st-key-nav_menu div[data-testid="stPageLink"] a:active {
    transform: scale(.98);
}
.stButton button:focus-visible,
.stDownloadButton button:focus-visible,
.stLinkButton a:focus-visible,
.st-key-nav_menu div[data-testid="stPageLink"] a:focus-visible {
    outline: 2px solid #ff9bd4 !important;
    outline-offset: 3px !important;
}

/* Progress bars, links and separators */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #a124f0, #f06a70);
}
a { -webkit-tap-highlight-color: transparent; }
hr { border-color: #ffffff30; }

/* ================== TABLET / MOBILE ================== */
@media screen and (max-width: 768px) {
    .st-key-nav_menu {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 9px !important;
        padding: 10px !important;
        border-radius: 18px !important;
        margin-bottom: 14px !important;
    }
    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-top: 1rem !important;
    }
    .big { font-size: clamp(2rem, 8vw, 2.6rem); }
    .st-key-nav_menu div[data-testid="stPageLink"] a {
        min-height: 52px !important;
        padding: 10px 5px !important;
        font-size: 14px !important;
        border-radius: 12px !important;
        transform: none !important;
    }
    .card { padding: 16px; min-height: auto; }
    .photo, .photo-placeholder { width: min(250px, 75vw); }
}

/* Stack content columns on narrow phones to prevent squeezed layouts/overflow. */
@media screen and (max-width: 640px) {
    .stHorizontalBlock {
        flex-wrap: wrap !important;
        gap: 1rem !important;
    }
    .stHorizontalBlock > [data-testid="column"] {
        flex: 1 1 100% !important;
        width: 100% !important;
        min-width: 100% !important;
    }
    .st-key-nav_menu {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }
    .st-key-nav_menu > [data-testid="stElementContainer"],
    .st-key-nav_menu [data-testid="stElementContainer"] {
        min-width: 0 !important;
    }
    .photo, .photo-placeholder { margin: 16px auto; }
}

@media screen and (max-width: 380px) {
    .st-key-nav_menu {
        gap: 7px !important;
        padding: 8px !important;
    }
    .st-key-nav_menu div[data-testid="stPageLink"] a {
        font-size: 13px !important;
        padding: 9px 3px !important;
        min-height: 50px !important;
    }
    .block-container {
        padding-left: .75rem !important;
        padding-right: .75rem !important;
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        transition-duration: .01ms !important;
        animation-duration: .01ms !important;
        scroll-behavior: auto !important;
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
        figsize=(10, 10),
        facecolor="#0e0216",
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
