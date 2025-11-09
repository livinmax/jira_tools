from jira.client import JIRA
import pandas as pd

# Read excel template, with columns from list columns
columns = ['Row#', 'ID', 'Time', 'Description']
path = '*** YOUR PATH TO FILE ***'
filename = '*** YOUR FILENAME ***'
df_in = pd.read_excel(path + filename)

# Jira Authorization

jira_server = "https://*** YOUR SERVER***.com/"
jira_user = "*** YOUR USER ***"
jira_password = "*** YOUR PASSWORD ***"
jira_server = {'server': jira_server}
jira = JIRA(options=jira_server, basic_auth=(jira_user, jira_password))  # <--- open connection

# Create Jira task
for k in range(0, len(df_in['Row#'])):
    jiratimepost = jira.add_worklog(issue=str(df_in.at[k, 'ID']), comment=str(df_in.at[k, 'Description']),
                                    timeSpent=str(df_in.at[k, 'Time']))

jira.close()  # <--- close connection
print('Completed')