from agents import build_reader_agent,build_search_agent,writer_chain,critic_chain

def run_research_pipeline(topic:str)->dict:
    state={}

    #search agent working
    print("\n"+" ="*50)
    print("step 1 -- search agent working...")
    print("="*50)

    search_agent=build_search_agent()
    search_result=search_agent.invoke({
        "messages":[("user",f"Find recent , reliable and detailed information about : {topic}")]

    })

    state["search_results"]=search_result['messages'][-1].content

    print("\n Search result :",state["search_results"])

    #step2 reader agent
    print("\n"+" ="*50)
    print("step 2 -- scrape agent working...")
    print("="*50)

    reader_agent=build_reader_agent()
    reader_result=reader_agent.invoke({
        "messages":[("user",
           f"Based on the following search results about ' {topic}', "
           f"pick the most relevant URL and sscrape it for deeper content.\n\n"
           f"Search results :\n {state['search_results'][:800]}"          
        
        )]
    })

    state['scraped_content']=reader_result['messages'][-1].content

    print("\nScraped content :",state["scraped_content"])

    #step3 writer chain
    print("\n"+" ="*50)
    print("step 3 -- writer agent working...")
    print("="*50)   

    combined_Result=(
        f"SEARCH RESULT :\n {state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"

    )

    state['report']=writer_chain.invoke({
        "topic":topic,
        "research":combined_Result
    })

    print(state['report'])

    print("\nFinal report\n",state['report'])

    print("\n"+" ="*50)
    print("step 4 -- critic is revieweing the report...")
    print("="*50)

    state["feedback"]=critic_chain.invoke({
        "report":state['report']
    })

    print("\nFinal feedback\n",state['feedback'])

    return state

if __name__=="__main__":
    topic=input("\n Enter a research topic : ")
    run_research_pipeline(topic)