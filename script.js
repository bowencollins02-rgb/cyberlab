
let completed = JSON.parse(localStorage.getItem("cyberlabCompleted") || "[]");

function updateProgress() {
    const progress = Math.round((completed.length / 6) * 100);
    document.getElementById("progress").textContent = progress + "%";
}

function completeCourse(index) {
    if (!completed.includes(index)) {
        completed.push(index);
        localStorage.setItem("cyberlabCompleted", JSON.stringify(completed));
    }

    updateProgress();
    alert("Module marked as completed!");
}

function checkPassword() {
    const password = document.getElementById("password").value;
    const result = document.getElementById("passwordResult");

    if (!password) {
        result.textContent = "Enter a sample password first.";
        return;
    }

    let score = 0;

    if (password.length >= 12) score++;
    if (/[A-Z]/.test(password)) score++;
    if (/[a-z]/.test(password)) score++;
    if (/[0-9]/.test(password)) score++;
    if (/[^A-Za-z0-9]/.test(password)) score++;

    const levels = [
        "Very weak",
        "Weak",
        "Fair",
        "Good",
        "Strong",
        "Very strong"
    ];

    result.textContent = "Estimated strength: " + levels[score] +
        " (" + score + "/5)";
}

function showPhishing() {
    const result = document.getElementById("phishingResult");

    result.innerHTML = `
        <strong>Security challenge</strong><br><br>
        You receive an unexpected email claiming your account
        will be closed unless you verify your details immediately.
        <br><br>
        What should you do?
        <br><br>
        <button onclick="phishingAnswer(true)">Check through the official website</button>
        <button onclick="phishingAnswer(false)">Click the email link immediately</button>
    `;
}

function phishingAnswer(correct) {
    document.getElementById("phishingResult").textContent =
        correct
        ? "Correct! Verify requests through official channels."
        : "Not quite. Avoid unexpected links and verify independently.";
}

function answer(correct) {
    const result = document.getElementById("quizResult");

    if (correct) {
        result.textContent = "Correct! +10 points. Well done.";
    } else {
        result.textContent = "Incorrect. Review the question and try again.";
    }
}

updateProgress();
