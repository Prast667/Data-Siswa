const tableBody = document.querySelector("#studentsTable tbody");
const addForm = document.querySelector("#addForm");

// Load students
async function loadStudents() {
    const res = await fetch("/students");
    const data = await res.json();
    tableBody.innerHTML = "";
    data.forEach(s => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${s.id}</td>
            <td>${s.name}</td>
            <td>${s.age}</td>
            <td>${s.class}</td>
            <td>
                <button onclick="deleteStudent('${s.id}')">Delete</button>
            </td>
        `;
        tableBody.appendChild(row);
    });
}

// Add student
addForm.addEventListener("submit", async e => {
    e.preventDefault();
    const res = await fetch("/students", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name: document.getElementById("name").value,
            age: Number(document.getElementById("age").value),
            class: document.getElementById("class").value
        })
    });
    if (res.ok) {
        addForm.reset();
        loadStudents();
    }
});

// Delete student
async function deleteStudent(id) {
    await fetch(`/students/${id}`, { method: "DELETE" });
    loadStudents();
}

// Initial load
loadStudents();
