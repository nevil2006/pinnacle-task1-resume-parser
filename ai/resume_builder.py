def build_resume(parsed, job_description):
    jd = job_description.lower()

    skills = parsed.get("skills", [])

    return {
        "name": parsed["name"],
        "email": parsed["email"],
        "phone": parsed["phone"],
        "location": parsed["location"],
        "linkedin": parsed.get("linkedin", ""),
        "github": parsed.get("github", ""),
        "portfolio": parsed.get("portfolio", ""),

        "summary": (
            "Computer Vision Engineer with hands-on experience in building "
            "AI-driven and real-time vision systems. Skilled in Python, "
            "PyTorch, OpenCV, and deep learning, with a strong focus on "
            "production-ready AI solutions."
        ),

        "languages": ["Python", "Java"],
        "core_skills": skills,
        "tools": ["PyTorch", "TensorFlow", "OpenCV", "Docker", "Git"],

        "experience": [
            "Developed real-time computer vision pipelines using PyTorch and OpenCV.",
            "Built end-to-end AI workflows from preprocessing to deployment.",
            "Collaborated with teams to deliver scalable AI solutions."
        ],

        "projects": [
            "Real-time vehicle detection system achieving 92% accuracy.",
            "Smart traffic monitoring prototype approved for pilot deployment.",
            "Awarded 1st Prize – Ideathon & Project Expo."
        ],

        "education": [
            "B.Tech – Artificial Intelligence & Data Science (2023–2027)"
        ]
    }