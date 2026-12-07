const loadButton = document.getElementById("load-students");
const studentList = document.getElementById("student-list");
const errorMessage = document.getElementById("error-message");

loadButton.addEventListener("click", async () => {
    studentList.replaceChildren();
    errorMessage.textContent = "";

    try {
        const response = await fetch("http://127.0.0.1:8000/students");
        if (!response.ok) {
            throw new Error(`Request failed with status ${response.status}`);
        }

        const students = await response.json();
        for (const student of students) {
            const item = document.createElement("li");
            item.textContent = `${student.name}(${student.city})-${student.marks}`;
            studentList.appendChild(item);
        }
    } catch {
        errorMessage.textContent =
            "Could not load students. Check that the API is running and accessible.";
    }
});
