from src.preprocessing.resume_analyzer import analyze_resume


def test_resume_analysis():

    resume = """
    EDUCATION

    B.Tech Computer Science

    SKILLS

    Python, Pandas, NumPy, SQL, Scikit-learn

    EXPERIENCE

    Data Science Intern
    Worked for 3 months on machine learning projects.

    PROJECTS

    Customer Churn Prediction
    Built a machine learning model using Python and Scikit-learn.
    """

    result = analyze_resume(resume)

    assert "python" in result["skills"]
    assert "pandas" in result["skills"]
    assert "scikit-learn" in result["skills"]

    assert result["internship"]["completed"] is True

    assert len(result["education"]) > 0