const API_URL =
    window.location.hostname === ""
        ? "http://127.0.0.1:8000"
        : "/api";


const form =
    document.getElementById(
        "career-form"
    );


const loading =
    document.getElementById(
        "loading"
    );


const errorMessage =
    document.getElementById(
        "error-message"
    );


const resultsSection =
    document.getElementById(
        "results-section"
    );


const inputSection =
    document.getElementById(
        "input-section"
    );


form.addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();

        errorMessage.classList.add(
            "hidden"
        );

        loading.classList.remove(
            "hidden"
        );

        const button =
            document.getElementById(
                "analyze-button"
            );

        button.disabled = true;


        const resume =
            document.getElementById(
                "resume"
            ).files[0];


        const targetCareer =
            document.getElementById(
                "target-career"
            ).value.trim();


        const internship =
            document.querySelector(
                'input[name="internship_completed"]:checked'
            );


        if (!resume) {

            showError(
                "Please upload your resume."
            );

            resetLoading();

            return;
        }


        if (!targetCareer) {

            showError(
                "Please enter your target career."
            );

            resetLoading();

            return;
        }


        if (!internship) {

            showError(
                "Please select your internship status."
            );

            resetLoading();

            return;
        }


        const formData =
            new FormData();


        formData.append(
            "resume",
            resume
        );


        formData.append(
            "target_career",
            targetCareer
        );


        formData.append(
            "internship_completed",
            internship.value
        );


        try {

            const response =
                await fetch(
                    `${API_URL}/analyze-career`,
                    {
                        method: "POST",
                        body: formData
                    }
                );


            const result =
                await response.json();


            if (!response.ok) {

                throw new Error(
                    result.detail ||
                    "Career analysis failed."
                );

            }


            displayResults(
                result.data
            );


        } catch (error) {

            showError(
                error.message
            );

        } finally {

            resetLoading();

        }

    }
);


function displayResults(
    data
) {

    inputSection.classList.add(
        "hidden"
    );

    resultsSection.classList.remove(
        "hidden"
    );


    document.getElementById(
        "career-name"
    ).textContent =
        `Target Career: ${data.career}`;


    document.getElementById(
        "career-score"
    ).textContent =
        formatScore(
            data.career_match_score
        );


    document.getElementById(
        "skill-score"
    ).textContent =
        formatScore(
            data.skill_match_percentage
        );


    document.getElementById(
        "internship-status"
    ).textContent =
        data.internship_completed
            ? "Completed"
            : "Not Completed";


    renderSkills(
        "matched-skills",
        data.matched_skills,
        "matched"
    );


    renderSkills(
        "missing-skills",
        data.missing_skills,
        "missing"
    );


    renderSkills(
        "market-skills",
        data.market_skills,
        "market"
    );


    renderSimilarJobs(
        data.similar_jobs
    );


renderLearningRoadmap(
    data.learning_roadmap
);
}


function renderSkills(
    elementId,
    skills,
    className
) {

    const container =
        document.getElementById(
            elementId
        );


    container.innerHTML = "";


    if (
        !skills ||
        skills.length === 0
    ) {

        container.textContent =
            "No data available.";

        return;

    }


    skills.forEach(
        function (skill) {

            const element =
                document.createElement(
                    "span"
                );

            element.className =
                `skill ${className}`;

            element.textContent =
                skill;

            container.appendChild(
                element
            );

        }
    );
}


function renderSimilarJobs(
    jobs
) {

    const container =
        document.getElementById(
            "similar-jobs"
        );


    container.innerHTML = "";


    if (
        !jobs ||
        jobs.length === 0
    ) {

        container.textContent =
            "No similar jobs found.";

        return;

    }


    jobs.forEach(
        function (job) {

            const element =
                document.createElement(
                    "div"
                );

            element.className =
                "job-item";

            if (
                typeof job === "string"
            ) {

                element.textContent =
                    job;

            } else {

                element.textContent =
                    JSON.stringify(
                        job
                    );

            }

            container.appendChild(
                element
            );

        }
    );
}


function formatScore(
    score
) {

    if (
        score === null ||
        score === undefined
    ) {

        return "--";

    }


    return `${Math.round(score)}%`;
}


function showError(
    message
) {

    errorMessage.textContent =
        message;

    errorMessage.classList.remove(
        "hidden"
    );
}


function resetLoading() {

    loading.classList.add(
        "hidden"
    );

    document.getElementById(
        "analyze-button"
    ).disabled = false;
}


document.getElementById(
    "new-analysis"
).addEventListener(
    "click",
    function () {

        resultsSection.classList.add(
            "hidden"
        );

        inputSection.classList.remove(
            "hidden"
        );

        form.reset();

        window.scrollTo(
            {
                top: 0,
                behavior: "smooth"
            }
        );

    }
);
function renderLearningRoadmap(roadmap) {

    const container =
        document.getElementById(
            "learning-roadmap"
        );

    container.innerHTML = "";

    if (!roadmap) {

        container.textContent =
            "No roadmap available.";

        return;
    }

    // Remove markdown escape characters
    roadmap = roadmap
        .replace(/\\#/g, "#")
        .replace(/\\\*/g, "*");

    const lines =
        roadmap.split("\n");

    let table = null;
    let tableRows = [];

    lines.forEach(line => {

        line = line.trim();

        if (!line) {
            return;
        }

        // Heading
        if (line.startsWith("## ")) {

            const heading =
                document.createElement("h3");

            heading.textContent =
                line
                    .replace(/^## /, "")
                    .replace(/\*\*/g, "");

            container.appendChild(
                heading
            );

            return;
        }

        // Bold Overall section
        if (
            line.startsWith("**Overall:**") ||
            line.startsWith("Overall:")
        ) {

            const overall =
                document.createElement("div");

            overall.className =
                "roadmap-overall";

            overall.innerHTML =
                line
                    .replace(
                        /^\*\*Overall:\*\*/,
                        ""
                    )
                    .replace(
                        /^Overall:/,
                        ""
                    )
                    .trim();

            container.appendChild(
                overall
            );

            return;
        }

        // Markdown table header
        if (
            line.startsWith("| Area")
        ) {

            table =
                document.createElement("table");

            table.className =
                "roadmap-table";

            const header =
                document.createElement("thead");

            const row =
                document.createElement("tr");

            const columns =
                line
                    .split("|")
                    .filter(Boolean)
                    .map(
                        item =>
                            item.trim()
                    );

            columns.forEach(column => {

                const th =
                    document.createElement("th");

                th.textContent =
                    column
                        .replace(
                            /\*\*/g,
                            ""
                        );

                row.appendChild(th);

            });

            header.appendChild(row);

            table.appendChild(header);

            const body =
                document.createElement("tbody");

            table.appendChild(body);

            container.appendChild(table);

            return;
        }

        // Ignore markdown separator
        if (
            line.match(
                /^\|[\s|:-]+\|$/
            )
        ) {
            return;
        }

        // Table rows
        if (
            line.startsWith("|") &&
            line.endsWith("|") &&
            table
        ) {

            const columns =
                line
                    .split("|")
                    .filter(Boolean)
                    .map(
                        item =>
                            item.trim()
                    );

            const row =
                document.createElement("tr");

            columns.forEach(column => {

                const td =
                    document.createElement("td");

                td.textContent =
                    column
                        .replace(
                            /\*\*/g,
                            ""
                        );

                row.appendChild(td);

            });

            table
                .querySelector("tbody")
                .appendChild(row);

            return;
        }

        // Normal text
        const paragraph =
            document.createElement("p");

        paragraph.textContent =
            line
                .replace(
                    /\*\*/g,
                    ""
                );

        container.appendChild(
            paragraph
        );

    });
}