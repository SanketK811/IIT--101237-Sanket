
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.chat_models import init_chat_model

load_dotenv()

# Student Database
students = {
    "101": {
        "name": "Pratik",
        "marks": [80, 75, 85, 90, 70]
    },
    "102": {
        "name": "Sanket",
        "marks": [70, 80, 65, 75, 85]
    },
    "103": {
        "name": "Aman",
        "marks": [30, 40, 35, 45, 50]
    }
}

# Tool 1: Search Student
@tool
def search_student(roll_no: str) -> str:
    """Search student details using roll number."""

    if roll_no in students:
        return f"Student Name: {students[roll_no]['name']}, Roll No: {roll_no}"

    return "Student not found."


# Tool 2: Check Marks
@tool
def check_marks(roll_no: str) -> str:
    """Get subject-wise marks of a student."""

    if roll_no not in students:
        return "Student not found."

    marks = students[roll_no]["marks"]

    subjects = ["Python", "Java", "DBMS", "AI", "Maths"]

    return str(dict(zip(subjects, marks)))


# Tool 3: Calculate Percentage
@tool
def calculate_percentage(roll_no: str) -> str:
    """Calculate student percentage using marks."""

    if roll_no not in students:
        return "Student not found."

    marks = students[roll_no]["marks"]

    percentage = sum(marks) / 500 * 100

    return f"Percentage: {percentage}%"


# Tool 4: Check Result
@tool
def check_result(roll_no: str) -> str:
    """Check whether student is Pass or Fail.
    Passing marks are 35 in each subject."""

    if roll_no not in students:
        return "Student not found."

    marks = students[roll_no]["marks"]

    if all(mark >= 35 for mark in marks):
        return "Result: PASS"

    return "Result: FAIL"


# Create LLM
model = init_chat_model(
    "groq:openai/gpt-oss-20b",
    temperature=0
)

# Create Agent
agent = create_agent(
    model=model,
    tools=[
        search_student,
        check_marks,
        calculate_percentage,
        check_result
    ],
    system_prompt="You are a Student Assistant Agent. "
                  "Help students check their details, marks, "
                  "percentage and results using their roll number. "
                  "Use the available tools to get accurate information."
)

# User Input
print("===== STUDENT ASSISTANT AGENT =====")

while True:

    question = input("\nAsk your question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you!")
        break

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\nAssistant:", response["messages"][-1].content)
