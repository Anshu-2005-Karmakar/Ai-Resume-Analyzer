from src.preprocessing.skill import extract_skills


def test_skill_extraction():

    resume = """
    I have experience with Python, Pandas, NumPy,
    SQL, Scikit-learn and Machine Learning.
    """

    skills = extract_skills(resume)

    assert "python" in skills
    assert "pandas" in skills
    assert "numpy" in skills
    assert "sql" in skills
    assert "scikit-learn" in skills
    assert "machine learning" in skills