
from agents import Agent, RunContextWrapper, Runner, function_tool
from pydantic import BaseModel
from connection import config
import asyncio


# 2. STUDENT PROFILE CONTEXT

# student = StudentProfile(
#     student_id="STU-456",
#     student_name="Hassan Ahmed",
#     current_semester=4,
#     total_courses=5
# )
class UserStudentInfo(BaseModel):
    student_id: str
    student_name: str
    current_semester: int
    total_courses: int
    
    

user = UserStudentInfo(student_id="STU-456", student_name="Hassan Ahmed", current_semester=4, total_courses=5)

@function_tool
def get_user_student_info(wrapper: RunContextWrapper[UserStudentInfo]):
    # rich.print(wrapper.context.name)
    return f'The user student info is {wrapper.context}'

personal_agent = Agent(
    name = "Agent",
    instructions="You are a helpful assistant, always call the tool to get user's information",
    tools=[get_user_student_info]
)
async def main():
    student_user = UserStudentInfo(
        
        student_id="STU-456",
        student_name="Hassan Ahmed",
        current_semester=4,
        total_courses=5
    )
    result = await Runner.run(
        personal_agent, 
        'What is the user student information?', 
        run_config=config,
        context = student_user #Local context
        )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())