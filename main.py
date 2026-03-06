import time

from src.google_services import get_services
from src.google_drive_token import get_start_token, save_token, load_token

from src.drive_monitor import monitor_drive_changes
from src.download_file import download_file
from src.get_study_notes import get_study_notes, upload_doc

docs_service, drive_service = get_services()
start_token = load_token()
processed_files = set()

if not start_token:
    start_token = get_start_token(drive_service)
    save_token(start_token)
    
while True:
    try:
        files, new_token = monitor_drive_changes(drive_service, start_token)
        if new_token:
            save_token(new_token)
            start_token = new_token
        for file in files:
            file_id = file["id"]
            if file_id in processed_files:
                continue
            processed_files.add(file_id)
            try:
                binary_file = download_file(file, drive_service)
                study_notes = get_study_notes(binary_file)
                upload_doc(docs_service, drive_service, "Notes", study_notes, file.get("parents", [None])[0])
            except Exception as e:
                print(f"Failed {file['name']}: {e}")
            
    except Exception as e:
        print("Loop error:", e) 
    time.sleep(15)


    
    
