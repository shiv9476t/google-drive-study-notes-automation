import io
from googleapiclient.http import MediaIoBaseDownload

#downloading file into memory
def download_file(file, drive_service):

    request = drive_service.files().get_media(fileId=file["id"])
    fh = io.BytesIO()
    downloader = MediaIoBaseDownload(fh, request)
    done = False
    while not done:
        status, done = downloader.next_chunk()
    fh.seek(0) 
    return fh

    
