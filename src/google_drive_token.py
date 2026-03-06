#module managing Google Drive Changes API checkpoint

import os

# gets a start page token representing the current Drive state
# used when initializing change tracking
def get_start_token(drive_service):
    page_token = drive_service.changes().getStartPageToken().execute()["startPageToken"]
    
    return page_token

# saves the latest change page token checkpoint
def save_token(token):
    with open("page_token.txt", "w") as f:
        f.write(token)

# loads the last saved change token (resume checkpoint)
def load_token():
    if os.path.exists("page_token.txt"):
        with open("page_token.txt") as f:
            return f.read()
    return None
