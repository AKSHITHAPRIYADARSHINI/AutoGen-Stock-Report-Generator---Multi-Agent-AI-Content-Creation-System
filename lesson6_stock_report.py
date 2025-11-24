import autogen

# Use GPT-4 Turbo (change to gpt-3.5-turbo if GPT-4 not available in your account)

llm_config = {"model": "gpt-4o-mini"}

# The task for the agents
task = (
    "Write a blogpost about the stock price performance of "
    "Nvidia (NVDA) in the past month. Today's date is 2025-09-11."
)

# Define agents
user_proxy = autogen.ConversableAgent(
    name="Admin",
    system_message="Give the task, and send instructions to writer to refine the blog post.",
    code_execution_config=False,
    llm_config=llm_config,
    human_input_mode="ALWAYS",   # You will provide feedback here
)

planner = autogen.ConversableAgent(
    name="Planner",
    system_message=(
        "Given a task, please determine what information is needed to complete the task. "
        "Note: all info must be retrieved using Python code. "
        "After each step is done, check progress and instruct next steps."
    ),
    description="Planner. Break down the task into code-executable steps.",
    llm_config=llm_config,
)

engineer = autogen.AssistantAgent(
    name="Engineer",
    llm_config=llm_config,
    description="Engineer. Write Python code based on Planner’s plan.",
)

executor = autogen.ConversableAgent(
    name="Executor",
    description="Executor. Run the Engineer’s code and return results.",
    human_input_mode="NEVER",
    code_execution_config={
        "last_n_messages": 3,
        "work_dir": "coding",   # results will be saved here
        "use_docker": False,
    },
)

writer = autogen.ConversableAgent(
    name="Writer",
    llm_config=llm_config,
    system_message=(
        "Writer. Write blogs in markdown format (inside md block). "
        "Take feedback from Admin and refine the blog."
    ),
    description="Writer. Create the final blog based on results.",
)

# Define group chat
groupchat = autogen.GroupChat(
    agents=[user_proxy, engineer, writer, executor, planner],
    messages=[],
    max_round=10,
    allowed_or_disallowed_speaker_transitions={
        user_proxy: [engineer, writer, executor, planner],
        engineer: [user_proxy, executor],
        writer: [user_proxy, planner],
        executor: [user_proxy, engineer, planner],
        planner: [user_proxy, engineer, writer],
    },
    speaker_transitions_type="allowed",
)

# Start the chat
manager = autogen.GroupChatManager(groupchat=groupchat, llm_config=llm_config)
groupchat_result = user_proxy.initiate_chat(manager, message=task)

# Print result at the end
print("\n=== Final GroupChat Result ===")
print(groupchat_result)