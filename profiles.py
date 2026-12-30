"""Twenty-four profiles written by hand, each with the role a person would expect
to see first. This is the evaluation set; it is small, hand-written and not
independent of whoever wrote the knowledge base, which the README states.
"""
from __future__ import annotations

EVAL = [
    (["python", "sql", "docker", "linux", "git"], "backend"),
    (["javascript", "html_css", "react", "typescript"], "frontend"),
    (["flutter", "kotlin", "git", "testing"], "mobile"),
    (["sql", "excel", "data_viz", "statistics"], "data_analyst"),
    (["python", "statistics", "pandas", "ml", "data_viz"], "data_scientist"),
    (["python", "ml", "deep_learning", "docker", "cloud"], "ml_engineer"),
    (["linux", "docker", "kubernetes", "ci_cd", "cloud"], "devops"),
    (["security", "networking", "linux", "python"], "security"),
    (["testing", "python", "communication"], "qa"),
    (["product", "communication", "ux_research", "sql"], "product"),
    (["figma", "ux_research", "communication"], "designer"),
    (["writing", "communication", "git"], "tech_writer"),
    (["embedded", "c_cpp", "linux", "testing"], "embedded"),
    (["sql", "linux", "python", "excel"], "dba"),
    (["python", "sql", "node", "java", "testing", "git"], "backend"),
    (["react", "javascript", "html_css", "figma", "git"], "frontend"),
    (["swift", "git", "testing", "figma"], "mobile"),
    (["excel", "sql", "communication", "data_viz"], "data_analyst"),
    (["python", "pandas", "ml", "sql", "statistics"], "data_scientist"),
    (["docker", "kubernetes", "linux", "python", "cloud"], "devops"),
    (["security", "networking", "cloud", "linux"], "security"),
    (["testing", "javascript", "sql", "communication"], "qa"),
    (["product", "communication", "writing", "data_viz"], "product"),
    (["c_cpp", "embedded", "git", "python"], "embedded"),
]
