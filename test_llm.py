from config.llm_config import llm



response=llm.invoke(

'''

Say hello in one sentence.

'''

)



print(response)
