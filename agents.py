from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search,scrape_url
from dotenv import load_dotenv

load_dotenv()

#model setup
llm=ChatGroq(model="openai/gpt-oss-120b",temperature=0)

#1st agent

def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt=(
            "You are a web research assistant. Use the available web_search tool "
            "to find information. Call it with a query string. Do not call or "
            "refer to any other tool. Summarize the results returned by the tool."
        ),
    )

#2nd agent

def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt=(
            "You are a page reader. Use the available scrape_url tool with a "
            "URL supplied in the search results. Do not call or refer to any "
            "other tool. Summarize the scraped page content."
        ),
    )

#writer chain

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),

    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])



writer_chain=writer_prompt|llm|StrOutputParser()



critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),

    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain=critic_prompt|llm|StrOutputParser()

