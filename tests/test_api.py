from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "running"


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy"
    }


def test_analyze_career():

    with open(
        "data/uploads/sample_resume.pdf",
        "rb"
    ) as resume:

        response = client.post(

            "/analyze-career",

            files={
                "resume": (
                    "sample_resume.pdf",
                    resume,
                    "application/pdf"
                )
            },

            data={
                "target_career":
                    "Machine Learning Engineer",

                "internship_completed":
                    "true"
            }
        )

    assert response.status_code == 200

    result = response.json()

    assert result["status"] == "success"

    assert "data" in result

    assert (
        result["data"]["career"]
        == "Machine Learning Engineer"
    )