from jira.client import JIRA
import openpyxl

# Authorization
jira_server = "http://***YOUR SERVER***.com/"
jira_user = "YOUR USER"
jira_password = "YOUR PASS"
jira_server = {'server': jira_server}
jira = JIRA(options=jira_server, basic_auth=(jira_user, jira_password))  # <--- open connection

# GetIssueslist

# Specify filters:
pid = "*** YOUR PROJECT"  # Your project
pidtxt = 'project=' + pid
asid = "YOUR USER"
astxt = "assignee=" + asid
res = 200  # Number of raws for selection
X = "Created >= '2022/07/01'"
D = "Created < '2022/07/31'"
issues_in_proj = jira.search_issues(pidtxt and astxt, maxResults=res)  # This object includes selected data

# Write to excel
wb = openpyxl.Workbook()
sheet = wb["Sheet"]
exrow = 2

# Header, fill 1 row
sheet.cell(row=1, column=1).value = "Task #"
sheet.cell(row=1, column=2).value = "Status"
sheet.cell(row=1, column=3).value = "Assugnee"
sheet.cell(row=1, column=4).value = "Creation date"
sheet.cell(row=1, column=5).value = "Author"
sheet.cell(row=1, column=6).value = "Description"
sheet.cell(row=1, column=7).value = "Shor description"
sheet.cell(row=1, column=8).value = "Comment"

# Fill the other raw's
for i in issues_in_proj:
    jissue = jira.issue(i)
    sheet.cell(row=exrow, column=1).value = jissue.key
    sheet.cell(row=exrow, column=3).value = str(jissue.fields.status)
    sheet.cell(row=exrow, column=4).value = str(jissue.fields.assignee)
    sheet.cell(row=exrow, column=5).value = jissue.fields.created[0:10]
    sheet.cell(row=exrow, column=6).value = str(jissue.fields.creator)
    sheet.cell(row=exrow, column=7).value = str(jissue.fields.description)
    sheet.cell(row=exrow, column=8).value = str(jissue.fields.summary)
    cnt = 0
    commentlst = []
    while cnt < len(jissue.fields.comment.comments):
        commentlst.append(jissue.fields.comment.comments[cnt].raw["body"])
        cnt += 1
    sheet.cell(row=exrow, column=9).value = str(commentlst)
    exrow += 1

jira.close() # <--- close connection

wb.save('Report.xlsx')
