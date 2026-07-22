function askAI() {

    let question = document.getElementById("question").value;
    let response = document.getElementById("response");

    if (question.trim() === "") {
        response.innerHTML = "Please enter your question.";
        return;
    }

    fetch("http://127.0.0.1:5000/ask", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            question: question
        })

    })

    .then(res => res.json())

    .then(data => {

        response.innerHTML = data.answer;

    })

    .catch(error => {

        response.innerHTML = "Error connecting to AI backend.";

        console.log(error);

    });

}