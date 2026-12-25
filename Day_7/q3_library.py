import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.chat_models import init_chat_model

load_dotenv()

# Library Database
books = {
    "python programming": "Available",
    "java programming": "Available",
    "data science": "Issued",
    "machine learning": "Available"
}

# Tool 1: Search Book
@tool
def search_book(title: str) -> str:
    """Search a book using its title."""

    for book in books:
        if title.lower() in book:
            return f"Book Found: {book}"

    return "Book not found."


# Tool 2: Check Availability
@tool
def check_availability(title: str) -> str:
    """Check whether a book is available."""

    title = title.lower()

    if title in books:
        return f"{title}: {books[title]}"

    return "Book not found."


# Tool 3: Issue Book
@tool
def issue_book(title: str, student_name: str) -> str:
    """Issue an available book to a student."""

    title = title.lower()

    if title not in books:
        return "Book not found."

    if books[title] == "Issued":
        return "Book is already issued."

    books[title] = "Issued"

    return f"{title} issued successfully to {student_name}."


# Tool 4: Return Book
@tool
def return_book(title: str) -> str:
    """Return an issued book."""

    title = title.lower()

    if title not in books:
        return "Book not found."

    if books[title] == "Available":
        return "This book is already available."

    books[title] = "Available"

    return f"{title} returned successfully."


# Create LLM
model = init_chat_model(
    "groq:openai/gpt-oss-20b",
    temperature=0
)

# Create Agent
agent = create_agent(
    model=model,
    tools=[
        search_book,
        check_availability,
        issue_book,
        return_book
    ],
    system_prompt=(
        "You are a Library Assistant Agent. "
        "Help students search books, check availability, "
        "issue books and return books. "
        "Always use the available tools to perform operations."
    )
)

# Main Program
print("===== LIBRARY ASSISTANT AGENT =====")

while True:

    question = input("\nEnter your query (or exit): ")

    if question.lower() == "exit":
        print("Thank you for using Library Assistant!")
        break

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\nAssistant:", response["messages"][-1].content)
