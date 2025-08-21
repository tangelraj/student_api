const form = document.getElementById("studentForm");
const list = document.getElementById("studentList");

// Fetch all students
async function fetchStudents() {
  const res = await fetch("/students");
  const data = await res.json();
  list.innerHTML = "";
  Object.values(data).forEach(student => {
    const li = document.createElement("li");
    li.innerHTML = `${student.name} (Roll: ${student.roll}, Grade: ${student.grade})
      <button onclick="deleteStudent(${student.id})">Delete</button>`;
    list.appendChild(li);
  });
}

// Add a student
form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const student = {
    name: document.getElementById("name").value,
    roll: document.getElementById("roll").value,
    grade: document.getElementById("grade").value
  };
  await fetch("/students", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(student)
  });
  fetchStudents();
  form.reset();
});

// Delete student
async function deleteStudent(id) {
  await fetch(`/students/${id}`, { method: "DELETE" });
  fetchStudents();
}

fetchStudents();
