from langchain_community.utilities import SQLDatabase
from dotenv import load_dotenv
import os
# from langchain_community.agents import create_sql_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.tools.sql_database.tool import (
    InfoSQLDatabaseTool,
    ListSQLDatabaseTool,
    QuerySQLCheckerTool,
    QuerySQLDatabaseTool,
)

DB_PATH = "sql_agent/database.sqlite"
db = SQLDatabase.from_uri("sqlite:///" + DB_PATH)
print(db.dialect)
# print(db.get_usable_table_names())



load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
llm = ChatGoogleGenerativeAI(temperature=0, model="gemini-2.0-flash",api_key=GOOGLE_API_KEY)


'''
SQL Agent Tools
query_player_stats: Player performance analytics
match_analysis: Match-level insights and comparisons
team_performance: Team statistics and trends
season_comparisons: Cross-season analysis
head_to_head: Team vs team historical data  
'''
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
# agent = create_sql_agent(llm, db, verbose=True)

def run_agent(nl_query: str) -> str:
    return agent.run(nl_query)
# print(run_agent("List all tables in the database"))

def list_tables() -> str:
    tool = ListSQLDatabaseTool(db=db)
    return tool.run("")



