import os

if __name__ == '__main__':
    print('Hello LangChain!')

    api_key = os.getenv('OPENAI_API_KEY')
    print(f'OpenAI API Key found: {api_key[:8]}...{api_key[-4:]}')
