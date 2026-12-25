import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.chat_models import init_chat_model

load_dotenv()

# Bank Account
balance = 10000

transactions = []

# Tool 1: Check Balance
@tool
def check_balance() -> str:
    """Check current bank account balance."""
    return f"Current Balance: Rs. {balance}"


# Tool 2: Deposit Money
@tool
def deposit_money(amount: int) -> str:
    """Deposit money into bank account."""
    global balance

    if amount <= 0:
        return "Invalid deposit amount."

    balance += amount
    transactions.append(f"Deposited Rs. {amount}")

    return f"Rs. {amount} deposited successfully. Balance: Rs. {balance}"


# Tool 3: Withdraw Money
@tool
def withdraw_money(amount: int) -> str:
    """Withdraw money from bank account."""
    global balance

    if amount <= 0:
        return "Invalid withdrawal amount."

    if amount > balance:
        return "Insufficient balance."

    balance -= amount
    transactions.append(f"Withdrawn Rs. {amount}")

    return f"Rs. {amount} withdrawn successfully. Balance: Rs. {balance}"


# Tool 4: Transaction History
@tool
def transaction_history() -> str:
    """Display recent bank transactions."""

    if not transactions:
        return "No transactions found."

    return "\n".join(transactions[-5:])


# Create LLM
model = init_chat_model(
    "groq:openai/gpt-oss-20b",
    temperature=0
)

# Create Banking Agent
agent = create_agent(
    model=model,
    tools=[
        check_balance,
        deposit_money,
        withdraw_money,
        transaction_history
    ],
    system_prompt=(
        "You are a Banking Assistant Agent. "
        "Help users check balance, deposit money, "
        "withdraw money and view transaction history. "
        "Always use the available tools for banking operations."
    )
)

# Main Program
print("===== BANKING ASSISTANT AGENT =====")

while True:

    question = input("\nEnter your banking query (or exit): ")

    if question.lower() == "exit":
        print("Thank you for using Banking Assistant!")
        break

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print("\nAssistant:", response["messages"][-1].content)
