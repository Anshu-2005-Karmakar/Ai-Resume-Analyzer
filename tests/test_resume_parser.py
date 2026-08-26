from src.preprocessing.resume_parser import (
    parse_resume
)


def test_txt_resume_parser():

    result = parse_resume(
        "data/uploads/sample_resume.txt"
    )

    assert result["raw_text"]

    assert "python" in result[
        "skills"
    ]

    assert result[
        "internship_detected"
    ] is True


def test_pdf_resume_parser():

    result = parse_resume(
        "data/uploads/sample_resume.pdf"
    )

    assert result["raw_text"]

    assert isinstance(
        result["skills"],
        list
    )

    assert isinstance(
        result["education"],
        list
    )

    assert isinstance(
        result["internship_detected"],
        bool
    )