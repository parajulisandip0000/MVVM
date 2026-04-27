class StudentViewModel {
    constructor() {
        this.students = [];
        this.statusMessage = "";
        this.editingStudentId = null;

        this.nameInput = document.getElementById("nameInput");
        this.subjectInput = document.getElementById("subjectInput");
        this.addButton = document.getElementById("addButton");
        this.studentList = document.getElementById("studentList");
        this.statusElement = document.getElementById("statusMessage");
    }

    async start() {
        this.addButton.addEventListener("click", () => this.saveStudent());
        await this.loadStudents();
    }

    async loadStudents() {
        const response = await fetch("/api/students");
        const data = await response.json();
        this.students = data.students;
        this.render();
    }

    async saveStudent() {
        const name = this.nameInput.value.trim();
        const subject = this.subjectInput.value.trim();

        if (!name || !subject) {
            this.statusMessage = "Please enter both name and subject.";
            this.render();
            return;
        }

        if (this.editingStudentId !== null) {
            await this.updateStudent(name, subject);
            return;
        }

        const response = await fetch("/api/students", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ name, subject })
        });

        const data = await response.json();

        if (!response.ok) {
            this.statusMessage = data.error;
            this.render();
            return;
        }

        this.students.push(data.student);
        this.statusMessage = "Student added successfully.";
        this.clearForm();
        this.render();
    }

    async updateStudent(name, subject) {
        const response = await fetch(`/api/students/${this.editingStudentId}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ name, subject })
        });

        const data = await response.json();

        if (!response.ok) {
            this.statusMessage = data.error;
            this.render();
            return;
        }

        const index = this.students.findIndex(
            (student) => student.id === this.editingStudentId
        );

        if (index !== -1) {
            this.students[index] = data.student;
        }

        this.statusMessage = "Student updated successfully.";
        this.clearForm();
        this.render();
    }

    startEdit(studentId) {
        const student = this.students.find((item) => item.id === studentId);
        if (!student) {
            return;
        }

        this.editingStudentId = student.id;
        this.nameInput.value = student.name;
        this.subjectInput.value = student.subject;
        this.statusMessage = "Editing selected student.";
        this.render();
    }

    async deleteStudent(studentId) {
        const response = await fetch(`/api/students/${studentId}`, {
            method: "DELETE"
        });

        const data = await response.json();

        if (!response.ok) {
            this.statusMessage = data.error;
            this.render();
            return;
        }

        this.students = this.students.filter((student) => student.id !== studentId);

        if (this.editingStudentId === studentId) {
            this.clearForm();
        }

        this.statusMessage = "Student deleted successfully.";
        this.render();
    }

    clearForm() {
        this.editingStudentId = null;
        this.nameInput.value = "";
        this.subjectInput.value = "";
    }

    render() {
        this.statusElement.textContent = this.statusMessage;
        this.studentList.innerHTML = "";
        this.addButton.textContent = this.editingStudentId === null
            ? "Add Student"
            : "Save Changes";

        for (const student of this.students) {
            const item = document.createElement("li");
            item.innerHTML = `
                <div class="student-info">
                    <span class="student-name">${this.escape(student.name)}</span>
                    <span class="student-subject">${this.escape(student.subject)}</span>
                </div>
                <div class="student-actions">
                    <button class="secondary-button" data-action="edit">Edit</button>
                    <button class="danger-button" data-action="delete">Delete</button>
                </div>
            `;

            item.querySelector('[data-action="edit"]').addEventListener("click", () => {
                this.startEdit(student.id);
            });
            item.querySelector('[data-action="delete"]').addEventListener("click", () => {
                this.deleteStudent(student.id);
            });

            this.studentList.appendChild(item);
        }
    }

    escape(text) {
        return text
            .replaceAll("&", "&amp;")
            .replaceAll("<", "&lt;")
            .replaceAll(">", "&gt;")
            .replaceAll('"', "&quot;");
    }
}

const viewModel = new StudentViewModel();
viewModel.start();
