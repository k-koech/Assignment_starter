import React, { useState, useEffect } from "react";

function StudentForm({ onSubmit, editingStudent }) {
  const [name, setName] = useState("");
  const [course, setCourse] = useState("");

  useEffect(() => {
    if (editingStudent) {
      setName(editingStudent.name);
      setCourse(editingStudent.course);
    }
  }, [editingStudent]);

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit({ name, course });
    setName("");
    setCourse("");
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        placeholder="Student name"
        value={name}
        onChange={(e) => setName(e.target.value)}
        required
      />

      <input
        placeholder="Course"
        value={course}
        onChange={(e) => setCourse(e.target.value)}
        required
      />

      <button type="submit">
        {editingStudent ? "Update" : "Add"}
      </button>
    </form>
  );
}

export default StudentForm;