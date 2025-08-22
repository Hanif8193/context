
from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
from connection import config
import asyncio

# 3. LIBRARY BOOK CONTEXT
# library_book = LibraryBook(
#     book_id="BOOK-123",
#     book_title="Python Programming",
#     author_name="John Smith",
#     is_available=True
# )


class UserLibraryInfo(BaseModel):
    book_id: str
    book_title: str
    author_name: str
    is_available: bool
   
   
    
    

user = UserLibraryInfo(book_id="BOOK-123", book_title="Python Programming", author_name="John Smith", is_available=True)

@function_tool
def get_user_library_info(wrapper: RunContextWrapper[UserLibraryInfo]):
    # rich.print(wrapper.context.name)
    return f'The user student info is {wrapper.context}'

personal_agent = Agent(
    name = "Agent",
    instructions="You are a helpful assistant, always call the tool to get user's information",
    tools=[get_user_library_info]
)
async def main():
    library_user = UserLibraryInfo(
        
        book_id="BOOK-123",
        book_title="Python Programming",
        author_name="John Smith",
        is_available=True
        
        
    )
    result = await Runner.run(
        personal_agent, 
        'What is the user library information?', 
        run_config=config,
        context = library_user #Local context
        )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())