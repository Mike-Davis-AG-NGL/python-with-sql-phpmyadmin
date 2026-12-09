from user_details import get_student_details
from database import insert_student

# Collect student details
name, age, email = get_student_details()

# Store details in MySQL
insert_student(name, age, email)
