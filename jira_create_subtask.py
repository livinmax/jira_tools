from jira.client import JIRA
import pandas as pd

# Read excel template, with columns from list columns
columns = [
    'rowindex',
    'project',
    'summary',
    'description',
    'issuetype',
    'subtask',
    'parent',
    'assignee',
    'reporter']

path = '*** YOUR PATH TO FILE ***'
filename = '*** YOUR FILENAME ***'
df_in = pd.read_excel(path + filename)

# Jira Authorization

jira_server = "https://*** YOUR SERVER***.com/"
jira_user = "*** YOUR USER ***"
jira_password = "*** YOUR PASSWORD ***"
jira_server = {'server': jira_server}
jira = JIRA(options=jira_server, basic_auth=(jira_user, jira_password))  # <--- open connection

# Subtask creation in Jira
lst_task_numb = []
for i in range(2, len(df_in)):
    subtask = {
        'project': {'id': df_in.at[i, "project"]},
        'summary': df_in.at[i, "summary"],
        'description': '',
        'issuetype': {'id': df_in.at[i, "issuetype"]},  # Subtask
        'parent': {'key': df_in.at[i, "parent"]},  # Subtask ID
        'assignee': {'name': df_in.at[i, "assignee"]},  # Assignee
        'reporter': {'name': str(df_in.at[i, "reporter"])}}  # Reporter
    child = jira.create_issue(fields=subtask, notify=False)
    lst_task_numb.append(child.key)
jira.close()  # <--- close connection

print(lst_task_numb)
