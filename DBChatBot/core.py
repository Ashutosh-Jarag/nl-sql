from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from db_connection import query_execution

api_key = "AIzaSyC6DhVkustMpCWZybz3jeGxIUR3d776vKg"

# Defining LLM model
llm = ChatGoogleGenerativeAI(
    model='gemini-2.0-flash',
    google_api_key=api_key,
    temperature=0.2,
    top_p=1
)

# Writing file content into a variable
with open("airline_database_description.txt", "r") as file_object:
    db_description = file_object.read()

# user_promt = input("Enter your prompt: ")

def execute_workflow(user_prompt: str) -> str:
    query_generation_prompt = ChatPromptTemplate([
        ('system', 'You are a professional MySQL query writer. Your task is to write MySQL queries for provided database schema description for User Query. Strictly use database schema description provided into prompt for query writing, do not add any other information. Provide plain query in plain text.'),
        ('human', "{user_response}.\n\nDatabase Description:\n{description}")
    ])

    # Instanciating the prompt
    prompt = query_generation_prompt.invoke({'user_response':user_prompt, 'description':db_description})

    # Generating query from the prompt
    sql_query = llm.invoke(prompt)

    # Formatting the query for query execution 
    temp_query = str(sql_query.content[6:])
    main_query = str(temp_query[:-4])

    print(main_query.strip())

    # Retrieving data form the database
    data = query_execution(main_query.strip())

    data2NL_prompt = ChatPromptTemplate([
        ('system', 'Your task is to summarize data that is fetched from the database in natural language. Follow the prefessional tone in your response, and do not add ohter information or don\'t hallucinate'),
        ('human', 'Data:\n{data}')
    ])

    nl_prompt = data2NL_prompt.invoke({'data':data})

    response = llm.invoke(nl_prompt)

    return response.content
