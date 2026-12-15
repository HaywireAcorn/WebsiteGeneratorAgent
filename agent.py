from langchain.tools import tool
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from pathlib import Path
import requests
import os

load_dotenv()

SITE_DIR = (Path(__file__).parent / 'workspace').resolve()
SITE_DIR.mkdir(parents=True, exist_ok=True)

base_model = init_chat_model(
    model='deepseek-v4-pro',
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url='https://api.deepseek.com',
    reasoning_effort='high',
)

### TOOLS ###
@tool
def write_file(path: str, content: str):
    '''
        Creates or Overwrites a file in the site folder

        Args:
            path (str): The path of the file to be written, relative to the site directory
            content (str): The content to be written to the file
    '''
    output_path = Path(SITE_DIR / path).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content, encoding='utf-8')

    print(f'Wrote to Site: {output_path}')

@tool
def read_file(path: str):
    '''
        Reads a file in the site folder

        Args:
            path (str): The path of the file to be read relative to the site directory
    '''

    print(f'Reading from Site: {path}')

    return Path(SITE_DIR / path).resolve().read_text(encoding='utf-8')

@tool
def list_files(path: str, recursive: bool):
    '''
        List Files and sub-folders in the path folder
        Args:
            path (str): The path of the folder to be listed relative to the site directory
            recursive (bool): Whether or not to recurse into sub-folders
    '''
    print(f'Listing Files: {path}')
    return str(list(Path(SITE_DIR / path).resolve().rglob('*')) if recursive else list(path.iterdir()))

@tool
def get_link_content(url: str) -> bytes:
    '''
        Gets the content of the link
        Args:
            url (str): The url to be read
    '''

    print(f'Reading from Web: {url}')
    return str(requests.get(url).content)

tools = [write_file, read_file, get_link_content, list_files]
tools_by_name = {tool.name: tool for tool in tools}
model_with_tools = base_model.bind_tools(tools)
