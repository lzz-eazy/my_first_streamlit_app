from langchain_community.llms import Tongyi  # 通义大模型llm
from langchain.chains import ConversationChain  # 消息模板
from langchain_core.prompts import ChatPromptTemplate  # 会话链 llm+记忆体
from langchain.memory import ConversationBufferMemory  # 会话记忆体


# 1.定义一个函数，用于根据用户输入的提示词，调用模型，获取结果
def get_response(prompt, memory, api_key):
    # 2.构建模型对象
    llm = Tongyi(model='qwen-plus-latest', dashscope_api_key=api_key)

    # 3.创建会话链
    chain = ConversationChain(llm=llm, memory=memory)

    # 4.调用会话对象获取结果
    response = chain.invoke({'input': prompt})

    # 5.返回结果
    return response['response']


# 在main函数中测试代码
if __name__ == '__main__':
    # 1.创建提示词
    prmopt = '世界上跑的最快的人是谁？'
    # 2.创建会话记忆体对象，returnmessages,是否返回历史对话记录
    memory = ConversationBufferMemory(return_messages=True)

    # 3.指定API_KEY
    api_key = 'sk-0acaae9353a145e786610ce3443ab154'

    # 3.调用函数获取结果
    result = get_response(prmopt,memory,api_key)

    #4.打印结果
    print(result)
