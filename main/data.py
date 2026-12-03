"""All portfolio content lives here. Edit this file to update your information."""

PROFILE = {
    "name": "Jasmine Manocha",
    "first": "JASMINE",
    "last": "MANOCHA",
    "role": "Aspiring Frontend / Full Stack Developer",
    "intro": ("I am a motivated BCA student at IGNOU and a Python Full Stack Development + AI trainee at DUCAT. "
              "I enjoy building responsive web projects, exploring technology and developing practical solutions through code."),
    "summary": ("I have designed and deployed six responsive web projects on Vercel and completed a hands-on web developer "
                "internship at InAmigos Foundation. I hold certifications in Python and SQL and have participated in an AI workshop."),
    "objective": "I am seeking an internship or entry-level opportunity in frontend or full stack development.",
    "tagline": "Building ideas into digital experiences.",
    "email": "jasminemanocha696@gmail.com",
    "github": "https://github.com/Jxsmine-here",
    "linkedin": "https://www.linkedin.com/in/jasmine-manocha-0077a835b/",
}

ABOUT = [
    "I am currently pursuing my Bachelor of Computer Applications from IGNOU and studying Python Full Stack Development + AI at DUCAT.",
    "My learning journey has involved building responsive websites, exploring frontend development, working with APIs, learning Python programming and understanding database fundamentals.",
    "I enjoy turning ideas into functional web experiences and continuously improving my technical and problem-solving abilities.",
    "Having completed a web developer internship and participated in an AI workshop, I am looking forward to gaining more practical experience and growing as a developer.",
]

ABOUT_CARDS = [
    {"icon": "🎓", "title": "BCA Student", "text": "IGNOU"},
    {"icon": "🐍", "title": "Python Full Stack + AI", "text": "Trainee at DUCAT"},
    {"icon": "🚀", "title": "Six Deployed Projects", "text": "Responsive web projects on Vercel"},
    {"icon": "💼", "title": "Web Dev Internship", "text": "Completed at InAmigos Foundation"},
]

SKILLS = [
    {"icon": "🎨", "title": "Frontend Development", "items": ["HTML5", "CSS3", "JavaScript", "Responsive Web Design"]},
    {"icon": "🧩", "title": "Programming & Database Fundamentals", "items": ["Python Programming", "SQL (Basic)", "Database Fundamentals", "API Integration"]},
    {"icon": "🛠️", "title": "Tools & Deployment", "items": ["Git", "GitHub", "Vercel Deployment"]},
    {"icon": "✨", "title": "AI", "items": ["AI Prompt Engineering"]},
    {"icon": "🤝", "title": "Professional Skills", "items": ["Debugging & Problem Solving", "Communication & Teamwork", "Time Management"]},
]

# Add a project by appending a dict. Optional keys: "type", "github", "tech", "image"
# (image = path under static/, e.g. "main/images/nova.jpg"). Only add github/tech when confirmed.
PROJECTS = [
    {"title": "Nova Digital", "type": "Multipage Website",
     "description": "Designed a responsive multipage website with consistent layout, navigation and styling across all pages.",
     "url": "https://nova-digital-rho.vercel.app/"},
    {"title": "DevStack",
     "description": "Developed a clean, responsive web project for developers with an organized layout for easy browsing.",
     "url": "https://dev-stack-sigma-seven.vercel.app/"},
    {"title": "AI Prompts Vault", "feature": True,
     "description": "Created a web app that collects and organizes useful AI prompts for quick discovery and reuse.",
     "url": "https://prompts-vault-ashy.vercel.app/"},
    {"title": "ProConvert",
     "description": "Engineered a user-friendly conversion tool with a simple interface and quick results.",
     "url": "https://pro-convert.vercel.app/"},
    {"title": "Checkmate",
     "description": "Implemented an interactive, responsive web app focused on usability and clean design.",
     "url": "https://checkmate-two-rho.vercel.app/"},
    {"title": "Weather App", "feature": True,
     "description": ("Integrated a weather API to fetch real-time data and display temperature, conditions, humidity and wind "
                     "for any searched city. Handled API requests, dynamic page updates and a responsive layout."),
     "url": "https://weather-app-indol-omega-26.vercel.app/"},
]

EXPERIENCES = [
    {"kind": "Internship", "title": "Web Developer Intern", "org": "InAmigos Foundation", "date": "July 2026 (2 weeks)",
     "description": "Contributed to web development tasks within the foundation's team during a hands-on internship.",
     "points": ["Applied frontend skills to develop and refine responsive web pages.",
                "Collaborated with team members.",
                "Followed mentor guidance to complete assigned tasks on schedule."]},
    {"kind": "Workshop", "title": "AI Workshop", "org": "Krutrim Insights", "date": "21 July 2026",
     "description": "Participated in an AI workshop.", "points": []},
]

EDUCATION = [
    {"org": "IGNOU", "title": "Bachelor of Computer Applications (BCA)", "status": "Pursuing · Semester 2"},
    {"org": "DUCAT", "title": "Python Full Stack Development + AI", "status": "Currently pursuing"},
    {"org": "St. Thomas Girls Senior Secondary School", "title": "Class 12", "status": "Completed"},
]

CERTIFICATIONS = [
    {
        "title": "Python Developer Certificate",
        "issuer": "SoloLearn",
        "link": "https://www.sololearn.com/certificates/CC-YU8IUTYB"
    },
    {
        "title": "SQL (Basic) Certificate",
        "issuer": "HackerRank",
        "link": "https://www.hackerrank.com/certificates/e709dc117c49"
    },
]

NAV = [("home", "Home"), ("about", "About"), ("skills", "Skills"), ("projects", "Projects"),
       ("experiences", "Experiences"), ("education", "Education"), ("contact", "Contact Me")]

CONTEXT = {"p": PROFILE, "about": ABOUT, "about_cards": ABOUT_CARDS, "skills": SKILLS, "projects": PROJECTS,
           "experiences": EXPERIENCES, "education": EDUCATION, "certs": CERTIFICATIONS, "nav": NAV}
