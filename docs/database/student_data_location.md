# Where student data is stored

The main student master data is stored in the **Academic Student Info** DocType, in the MariaDB table `tabAcademic Student Info`. It is the IIT Guwahati student lookup list used by fellowship and project-staff flows. It contains fields such as student name (`sname`), roll number (`roll_no`), email (`email_id`), and department (`d_name`).

Related student records are stored separately:

- **Top Up Fellowship Student** (`tabTop Up Fellowship Student`) contains student rows attached to Top Up Fellowship applications. It is a child table, so its rows link back to a parent fellowship application.
- **studentdetails_** (`tabstudentdetails_`) is a legacy student-details table used for project payment records.

For a general question such as “Where is the students data?”, answer that the master list is in **Academic Student Info** (`tabAcademic Student Info`). Mention the other tables only when the question asks about fellowship application rows or legacy payment details. A table location does not mean the assistant has retrieved or displayed any individual student records.
