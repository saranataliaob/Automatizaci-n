#!/usr/bin/env python3
# coding: utf-8

import urllib.request
import os

TARGET_URL = 'https://www.python.org/ftp/python/2.7.4/Python-2.7.4.tgz'
TARGET_FILE = 'Python-2.7.4.tgz'

def resume_download():
    file_exists = os.path.exists(TARGET_FILE)
    downloaded_bytes = os.path.getsize(TARGET_FILE) if file_exists else 0

    req = urllib.request.Request(TARGET_URL)
    
    if downloaded_bytes > 0:
        print(f"Resuming download from byte {downloaded_bytes}")
        req.add_header('Range', f'bytes={downloaded_bytes}-')

    try:
        with urllib.request.urlopen(req) as response:
            total_size = int(response.getheader('Content-Length', '0'))
            print(f"Total size to download: {total_size + downloaded_bytes} bytes")

            mode = 'ab' if file_exists else 'wb'
            with open(TARGET_FILE, mode) as out_file:
                block_size = 8192
                while True:
                    buffer = response.read(block_size)
                    if not buffer:
                        break
                    out_file.write(buffer)

        print(f"Download completed: {TARGET_FILE}")
    except urllib.error.HTTPError as e:
        if e.code == 416:
            print("File already fully downloaded.")
        else:
            print(f"HTTP Error: {e.code} - {e.reason}")
    except Exception as e:
        print(f"Download failed: {e}")

if __name__ == '__main__':
    resume_download()
