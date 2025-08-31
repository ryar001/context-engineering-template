# main.py
import asyncio
from autogen import UserProxyAgent
from agents.coder_agent import CoderAutogenAgent
from agents.critic_agent import CriticAutogenAgent
from models import CodeOutput, ReviewOutput

async def main():
    # Create agents
    coder = CoderAutogenAgent("Coder")
    critics = [
        CriticAutogenAgent("Critic1", reviewer_name="Alice"),
        CriticAutogenAgent("Critic2", reviewer_name="Bob")
    ]
    user = UserProxyAgent("User", human_input_mode="NEVER")

    # Initial task
    task = "Write a Python function that calculates Fibonacci numbers recursively."
    task_message = {"role": "user", "content": task}

    code_messages = [task_message]
    max_iterations = 3

    for iteration in range(max_iterations):
        print(f"\n--- Iteration {iteration + 1} ---")

        # Coder generates code
        coder_reply = await coder.generate_reply(code_messages, sender=user.name)
        code_messages.append({"role": "assistant", "content": coder_reply["content"]})
        code_output = CodeOutput.model_validate_json(coder_reply["content"])
        print(f"Coder Output:\n{code_output.code}")

        # Critics review code
        critic_reviews = []
        for critic in critics:
            critic_reply = await critic.generate_reply([coder_reply], sender=coder.name)
            review = ReviewOutput.model_validate_json(critic_reply["content"])
            critic_reviews.append(review)
            print(f"{review.reviewer} Review: {review.comments}")

        # Compile feedback for next iteration
        feedback = " | ".join([r.comments for r in critic_reviews])
        print(f"Compiled Feedback for next iteration: {feedback}")
        code_messages.append({"role": "system", "content": feedback})

if __name__ == "__main__":
    asyncio.run(main())