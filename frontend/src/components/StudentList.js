import React from "react";

function StudentList({ students, onEdit, onDelete }) {
  return (
    <div>
      {students.map((student) => (
        <div key={student.id} style={{ marginTop: "10px" }}>
          <strong>{student.name}</strong> - {student.course}

          <button onClick={() => onEdit(student)}>Edit</button>
          <button onClick={() => onDelete(student.id)}>Delete</button>
        </div>
      ))}
    </div>
  );
}

export default StudentList;