"""Roles and the skills they lean on.

Weights are 0-3: 3 is the skill the role is hired for, 1 is a skill that helps.
This is a curated knowledge base, not something learned from data, and the README
says so. Every skill here also appears in SKILLS with its Arabic label.
"""
from __future__ import annotations

SKILLS = {
    "python": "بايثون",
    "javascript": "جافاسكريبت",
    "typescript": "تايبسكريبت",
    "sql": "SQL",
    "html_css": "HTML و CSS",
    "react": "React",
    "node": "Node",
    "java": "جافا",
    "kotlin": "كوتلن",
    "swift": "سويفت",
    "flutter": "Flutter",
    "c_cpp": "C و C++",
    "embedded": "أنظمة مدمجة",
    "linux": "لينكس",
    "docker": "دوكر",
    "kubernetes": "كوبرنيتس",
    "ci_cd": "خطوط النشر",
    "cloud": "سحابة",
    "statistics": "إحصاء",
    "pandas": "تحليل بيانات",
    "ml": "تعلّم آلي",
    "deep_learning": "تعلّم عميق",
    "data_viz": "تصوير بيانات",
    "excel": "إكسل",
    "figma": "فيجما",
    "ux_research": "بحث المستخدم",
    "writing": "كتابة تقنية",
    "testing": "اختبارات",
    "security": "أمن",
    "networking": "شبكات",
    "git": "Git",
    "communication": "تواصل",
    "product": "تفكير منتج",
}

ROLES = {
    "backend": ("باك إند", {
        "python": 3, "sql": 3, "node": 2, "java": 2, "docker": 2, "linux": 2,
        "testing": 2, "git": 2, "cloud": 1, "security": 1, "communication": 1,
    }),
    "frontend": ("فرونت إند", {
        "javascript": 3, "html_css": 3, "react": 3, "typescript": 2, "git": 2,
        "figma": 1, "testing": 1, "communication": 1,
    }),
    "mobile": ("موبايل", {
        "kotlin": 3, "swift": 3, "flutter": 3, "git": 2, "testing": 2,
        "figma": 1, "communication": 1,
    }),
    "data_analyst": ("محلل بيانات", {
        "sql": 3, "excel": 3, "pandas": 2, "data_viz": 3, "statistics": 2,
        "communication": 2, "python": 1,
    }),
    "data_scientist": ("عالم بيانات", {
        "python": 3, "statistics": 3, "pandas": 3, "ml": 3, "data_viz": 2,
        "sql": 2, "communication": 1,
    }),
    "ml_engineer": ("مهندس تعلّم آلي", {
        "python": 3, "ml": 3, "deep_learning": 2, "docker": 2, "cloud": 2,
        "testing": 2, "linux": 1, "sql": 1,
    }),
    "devops": ("ديفوبس", {
        "linux": 3, "docker": 3, "kubernetes": 3, "ci_cd": 3, "cloud": 2,
        "python": 1, "security": 1, "networking": 1,
    }),
    "security": ("أمن معلومات", {
        "security": 3, "networking": 3, "linux": 2, "python": 2, "cloud": 1,
        "testing": 1, "communication": 1,
    }),
    "qa": ("ضمان جودة", {
        "testing": 3, "python": 2, "sql": 1, "communication": 2, "git": 1,
        "javascript": 1,
    }),
    "product": ("منتج", {
        "product": 3, "communication": 3, "sql": 2, "ux_research": 2,
        "data_viz": 1, "writing": 1,
    }),
    "designer": ("تصميم تجربة", {
        "figma": 3, "ux_research": 3, "html_css": 1, "communication": 2, "writing": 1,
    }),
    "tech_writer": ("كتابة تقنية", {
        "writing": 3, "communication": 2, "git": 1, "python": 1, "sql": 1,
    }),
    "embedded": ("أنظمة مدمجة", {
        "embedded": 3, "c_cpp": 3, "linux": 2, "testing": 2, "git": 1,
    }),
    "dba": ("قواعد بيانات", {
        "sql": 3, "linux": 2, "python": 2, "cloud": 1, "security": 1, "excel": 1,
    }),
}

# English labels, same keys. The page shows one language at a time.
EN_SKILLS = {
    "python": "Python", "javascript": "JavaScript", "typescript": "TypeScript", "sql": "SQL",
    "html_css": "HTML and CSS", "react": "React", "node": "Node", "java": "Java",
    "kotlin": "Kotlin", "swift": "Swift", "flutter": "Flutter", "c_cpp": "C and C++",
    "embedded": "Embedded systems", "linux": "Linux", "docker": "Docker",
    "kubernetes": "Kubernetes", "ci_cd": "CI pipelines", "cloud": "Cloud",
    "statistics": "Statistics", "pandas": "Data analysis", "ml": "Machine learning",
    "deep_learning": "Deep learning", "data_viz": "Data visualisation", "excel": "Excel",
    "figma": "Figma", "ux_research": "User research", "writing": "Technical writing",
    "testing": "Testing", "security": "Security", "networking": "Networking",
    "git": "Git", "communication": "Communication", "product": "Product thinking",
}

EN_ROLES = {
    "backend": "Backend", "frontend": "Frontend", "mobile": "Mobile",
    "data_analyst": "Data analyst", "data_scientist": "Data scientist",
    "ml_engineer": "ML engineer", "devops": "DevOps", "security": "Security engineer",
    "qa": "QA", "product": "Product", "designer": "Product designer",
    "tech_writer": "Technical writer", "embedded": "Embedded engineer",
    "dba": "Database admin",
}
