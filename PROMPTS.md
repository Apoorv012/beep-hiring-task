1.
@jobfeed/feed.py#40-42 
Based on the @data/jobs.json , I want you to create a fastapi backend, that serves a health endpoint along with a search endpoint which takes in city role_contains and freshers_only as input, and runs this function on the data based on the json file.

read the json file in the app.py (create this file inside the jobfeed folder)
Dont overcomplicate it 

2.
Update the endpoint to `GET /jobs?city=Pune&q=analyst` instead of the current `search` endpoint. 
Also sort the result to newest first. (do this inside the search function)
create a short requirements.txt which just has fastapi uvicorn n pytest
update readme to include the commands to setup, and run.
also mention the minimum python version requirement (3.10)
