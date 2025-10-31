# 1.导包
import streamlit as st
from langchain.memory import ConversationBufferMemory
from utils import get_response

# 2.设置左侧的侧边栏
with st.sidebar:
    # 让用户登录他/她的API-KEY
    api_key = st.text_input('请输入Tonyi账号的API Key', type='password')

    # 设置链接提示，用户点击链接会跳转到获取API Key的页面
    st.markdown(
        '[获取Tongyi账号的API Key](https://bailian.console.aliyun.com/?spm=5176.29619931.J_SEsSjsNv72yRuRFS2VknO.2.74cd405feD7uwx&tab=app#/api-key)')

# 3.设置标题
st.title('AI 妮妮')

# 4.创建会话记忆体，即：会话保持对象：聊天记录
if 'memory' not in st.session_state:
    # 走到这里说明用户第一次访问该页面，则创建一个会话记忆体
    st.session_state['memory'] = ConversationBufferMemory()
    st.session_state['messages'] = [{'role': 'ai', 'content': '你好！我是你的AI助手有什么，需要帮助你的吗?'}]

# 5.创建消息区，即：遍历会话记忆体中的所有聊天记录，并打印到消息区即可
for message in st.session_state['messages']:
    # message的数据格式为 {'role':'ai','content':'你好！我是你的AI助手有什么，需要帮助你的吗'}
    with st.chat_message(message['role']):
        st.write(message['content'])

# 6.创建文本框，接收用户的问题
prompt = st.chat_input('请输入您的问题:')

# 7.判断用户输入的内容不为空 程序继续执行
if prompt:
    # st.chat_message('user').write(prompt)
    # st.chat_message('user').markdown(f'### {prompt}')
    # st.chat_message('user').markdown(prompt)

    # 8.判断用户是否录入了API Key，如果没有提示用户录入
    if not api_key:
        st.warning('请先输入API Key！')
        st.stop()

    # 9.走到这里说明：1.用户已经录入了API Key；2.用户已经录入了具体的问题
    # 把用户信息，添加到：会话记忆体中
    st.session_state['messages'].append({'role': 'human', 'content': prompt})
    # 把用户信息，打印到：消息区
    st.chat_message('human').write(prompt)

    #10.调用自定义函数获取AI回复
    # 细节：加入等待提示
    with st.spinner('正在思考中...'):
        content = get_response(prompt,st.session_state['memory'],api_key)

    #11.把AI的回复：添加到：会话记忆体中；并打印到：消息区
    #细节：加入等待提示
    st.session_state['messages'].append({'role':'ai','content':content})
    st.chat_message('ai').write(content)

