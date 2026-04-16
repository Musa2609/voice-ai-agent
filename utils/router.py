from tools.file_ops import create_file
from tools.code_gen import write_code
from tools.summarizer import summarize
from tools.chat import chat

def route(intent, text):
    if "create_file" in intent:
        return create_file(text)
    elif "write_code" in intent:
        return write_code(text)
    elif "summarize" in intent:
        return summarize(text)
    else:
        return chat(text)