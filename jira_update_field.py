import sys
from jira.client import JIRA
import pandas as pd

# Read excel template, with columns from list columns
columns = ['key', 'priority']  #  <---Column names from excel file

path = '*** YOUR PATH TO FILE ***'
filename = '*** YOUR FILENAME ***'
df_in = pd.read_excel(path + filename)

# Jira Authorization

jira_server = "https://*** YOUR SERVER***.com/"
jira_user = "*** YOUR USER ***"
jira_password = "*** YOUR PASSWORD ***"
jira_server = {'server': jira_server}
jira = JIRA(options=jira_server, basic_auth=(jira_user, jira_password))  # <--- open connection


try:
    # Check Key column
    df_temp = df_in.drop(index=0)
    df_temp = df_temp[df_temp['key'].astype(bool)]

    # Update 'priority'
    df_temp_priority = df_temp[df_temp['priority'].astype(bool)]
    if len(df_temp_priority) != 0:
        df_temp_priority.reset_index(drop=True, inplace=True)
        df_temp_priority['priority'] = df_temp_priority['priority'].str.slice(0,1)
        for i in range(0, len(df_temp_priority)):
            issue = jira.issue(df_temp_priority.at[i, "key"])
            issue.update(priority={'id': str(df_temp_priority.at[i, "priority"])})

    jira.close()  # <--- close connection
except Exception as e:
    exc_type, exc_traceback, exc_tb = sys.exc_info()
    print(f'Issue is here {exc_type}, {exc_traceback}, {exc_tb}')