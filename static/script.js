async function generateCode() {

    const prompt =
        document.getElementById("prompt").value;

    document.getElementById("output")
        .innerText = "Generating...";

    const response = await fetch(
        "/generate",
        {
            method: "POST",
            headers: {
                "Content-Type":
                    "application/json"
            },
            body: JSON.stringify({
                prompt: prompt
            })
        }
    );

    const data = await response.json();

    document.getElementById("output")
        .innerText = data.code;
}
async function explainCode() {

    const code =
        document.getElementById("output")
        .innerText;

    document.getElementById(
        "explanation"
    ).innerText =
        "Explaining...";

    const response =
        await fetch(
            "/explain",
            {
                method: "POST",
                headers: {
                    "Content-Type":
                        "application/json"
                },
                body: JSON.stringify({
                    code: code
                })
            }
        );

    const data =
        await response.json();

    document.getElementById(
        "explanation"
    ).innerText =
        data.explanation;
}