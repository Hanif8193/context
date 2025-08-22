
from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
from connection import config
import asyncio

# bank_account = BankAccount(
#     account_number="ACC-789456",
#     customer_name="Fatima Khan",
#     account_balance=75500.50,
#     account_type="savings"
# )
class UserBankInfo(BaseModel):
    account_number: str
    customer_name: str
    account_balance: float
    account_type: str

user = UserBankInfo(account_number="ACC-789456", customer_name="Fatima Khan", account_balance=75500.50, account_type="savings")

@function_tool
def get_user_bank_info(wrapper: RunContextWrapper[UserBankInfo]):
    # rich.print(wrapper.context.name)
    return f'The user Bank info is {wrapper.context}'

personal_agent = Agent(
    name = "Agent",
    instructions="You are a helpful assistant, always call the tool to get user's information",
    tools=[get_user_bank_info]
)
async def main():
    bank_user = UserBankInfo(
        account_number="ACC-789456",
        customer_name="Fatima Khan",
        account_balance=75500.50,
        account_type="savings"
    )
    result = await Runner.run(
        personal_agent, 
        'What is the user bank information?', 
        run_config=config,
        context = bank_user #Local context
        )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())