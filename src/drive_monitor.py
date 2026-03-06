def monitor_drive_changes(drive_service, start_token):
    all_files = []
    page_token = start_token
    new_start_token = start_token

    while page_token:
        response = get_drive_changes(drive_service, page_token)
        files = extract_new_files(response)
        all_files.extend(files)
        page_token = response.get("nextPageToken")
        if "newStartPageToken" in response:
            new_start_token = response["newStartPageToken"]

    return all_files, new_start_token

# retrieves a batch of Google Drive changes since the given page token
def get_drive_changes(drive_service, page_token):
    response = drive_service.changes().list(
        pageToken=page_token,
        spaces="drive",
        fields="nextPageToken,newStartPageToken,changes(fileId,removed,file(name,id,mimeType,parents,trashed))"
    ).execute()

    return response

def extract_new_files(changes):
    files = []
    
    for change in changes.get("changes", []):
        #ignore deleted files
        if change.get("removed"):
            continue
        file_meta = change.get("file")
        if not file_meta:
            continue
        if file_meta.get("trashed"):
            continue
        if file_meta["mimeType"] == "application/pdf":
            files.append(file_meta)

    return files
        
    
    
    
    
    
    

