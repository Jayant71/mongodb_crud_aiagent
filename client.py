import dotenv
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
dotenv.load_dotenv()

uri = dotenv.get_key(dotenv.find_dotenv(), "uri")

client = MongoClient(uri, server_api=ServerApi('1'))
