import asyncio
from playwright.async_api import async_playwright
import time
import re
from schema.jobsearchergooglejobs_metadata import *
import os
from datetime import datetime
import pickle
import pandas as pd
import gspread
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import configparser
import shutil



country_location = None
job_title = None
jobs_data = []
country_location = None
job_title = None
url_count = 0
category = ''
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
creds_path_python = os.path.join(BASE_DIR, "creds/automation_secret.json")

async def scroll_to_bottom(page, pause_time: int = 2):
    """Scrolls to the bottom of the page until no new content is loaded."""
    last_height = await page.evaluate("() => document.body.scrollHeight")
    while True:
        await page.evaluate("() => window.scrollTo(0, document.body.scrollHeight)")
        await asyncio.sleep(pause_time)
        new_height = await page.evaluate("() => document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height
    print("✅ Reached bottom of the page.")



async def start_requests():
    global country_location
    global job_title
    global category
    for location in LOCATIONS:
        country_location=location
        for title in NON_TECHNICAL_JOB_TITLES:
            category='Non Technical'
            job_title=title
            main_url = SITE_URL_DAY.format(job_title=title, location=location)
            await scrape_jobs(main_url)
        create_sheet()
        jobs_data.clear()

        for title in TECHNICAL_JOBS_TITLES:
            category='Technical'
            job_title=title
            main_url = SITE_URL_DAY.format(job_title=title, location=location)
            await scrape_jobs(main_url)
        create_sheet()
        jobs_data.clear()

async def scrape_jobs(start_url):
    global url_count
    

    async with async_playwright() as p:
        url_count += 1
        # if url_count % 10 == 0:
        #     print("♻ Waiting for Chrome WebDriver to establish a fresh session and prevent tab crashes...")
        #     time.sleep(20)

        chrome_path = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chrome")

        if not chrome_path:
            raise Exception("Could not find a Chrome/Chromium installation.")

        browser = await p.chromium.launch_persistent_context(
            user_data_dir="/tmp/playwright",  # keeps cookies, sessions, etc.
            executable_path=chrome_path,
            headless=False
        )
        page = await browser.new_page()
        await page.goto(start_url, timeout=30000)
        # breakpoint()
        jobs_data.append({

                "Google URL": f'=== Data from: {job_title} ===',
                "Title":'',
                "Description":'',
                "Location":f'{'US Jobs' if 'United+States' in country_location else 'UK Jobs'}',
                "Company Name":'',
                "Platform URL":'',
                "Website":''})

        await scroll_to_bottom(page, pause_time=2)
        #await page.wait_for_timeout(3000)
        await page.wait_for_selector('div.main div[role="main"]', state="attached")
            
        listing_url = await page.locator(
            'div.main div.UFQ0Gb.SLPe5b div[role="main"] div#res div#search div[jsname="cKdk8"] '
            'div[jsname="iTtkOe"] div[jsname="y1Aese"] a.MQUd2b'
        ).all()

        for link in listing_url:
            try:
            
                await link.click()

                await page.wait_for_selector('div.main div:not([aria-hidden])', state="attached")

                google_url = await link.get_attribute("href")

                title = await page.locator(
                    'div.AQyBn div:not([aria-hidden]) div[jsname="H9tDt"] '
                    'div.JmvMcb h1.LZAQDf.cS4Vcb-pGL6qe-IRrXtf'
                    ).inner_text()

                description = await page.locator(
                        'div.AQyBn div:not([aria-hidden]) div[jsname="H9tDt"] '
                        'div.NgUYpe span'
                    ).all_inner_texts()

                location = await page.locator(
                        'div.AQyBn div:not([aria-hidden]) div[jsname="H9tDt"] '
                        'div.JmvMcb div.waQ7qe.cS4Vcb-pGL6qe-ysgGef'
                    ).inner_text()

                company_name = await page.locator(
                        'div.AQyBn div:not([aria-hidden]) div[jsname="H9tDt"] '
                        'div.VTMWGb div.Uc5v9 span.BK5CCe.cS4Vcb-pGL6qe-lfQAOe div.UxTHrf'
                    ).first.inner_text()

                time_stamp = await page.locator(
                        'div.AQyBn div:not([aria-hidden]) div[jsname="H9tDt"] '
                        'div.JmvMcb div.mLdNec div.nYym1e span.RcZtZb'
                    ).first.inner_text()

                platform_url = await page.locator(
                    'div.AQyBn div:not([aria-hidden]) div[jsname="H9tDt"] div.gwBWYe div[role="list"] span[jsname="m3CPue"] a'
                    ).evaluate_all("elements => elements.map(el => el.href)")

                # site = await page.locator(
                #     'div.AQyBn div:not([aria-hidden]) div[jsname="H9tDt"] '
                #     'c-wiz.KC5Y9 a'
                #     ).get_attribute("href")

                time_filter = 'hours ago' or 'hour ago' in time_stamp

                if (time_filter and ('United+States' in country_location and 'United States' in location) or
                            time_filter and ('United+Kingdom' in country_location and 'United Kingdom' in location)):
                    opportunity_data = {
                        "Google URL": google_url,
                        "Title":title,
                        "Description":description if description else "None",
                        "Location":location.split('•')[-2].strip() if location else "None",
                        "Company Name":company_name,
                        "Platform URL":platform_url,
                        "Website":''

                    }

                    if not any(data.get("Google URLv") == opportunity_data["Google URL"] and data.get('Platform URL') == opportunity_data["Platform URL"] for data in jobs_data):
                        jobs_data.append(opportunity_data)
                        print(f"Scraped: {opportunity_data['Location']}")

            except Exception as e:
                print(f'Error {e}')
                continue
        await browser.close()

    await browser.close()
    return jobs_data

def create_sheet():
    global category
    if not jobs_data:
        print("❌❌❌ Empty data")
        return

    filter_country = 'US' if 'United+States' in country_location else 'UK'
    SCOPES = ["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/spreadsheets"]
    sheet_file_name = f"{MONTH[datetime.now().strftime('%m')]} {filter_country}"
    sheet_tab_name = f"{datetime.now().strftime('%d-%m-%y %I:%M %p')}"
    root_folder_id = '1mQxuJYb-BgK9rj5-gWdA5LE5Z4D1TOIt'
    token_filter = 'token_py.pickle'

    # ==== Auth ====
    creds = None
    if os.path.exists(token_filter):
        with open(token_filter, "rb") as token:
            creds = pickle.load(token)
    if not creds:
        flow = InstalledAppFlow.from_client_secrets_file(creds_path_python, SCOPES)
        creds = flow.run_local_server(port=0)
        with open(token_filter, "wb") as token:
            pickle.dump(creds, token)

    drive_service = build('drive', 'v3', credentials=creds)
    gspread_client = gspread.authorize(creds)

    # ==== 📁 Create/Find YEAR Folder ====
    year_str = datetime.now().strftime("%Y")
    folder_query = (
        f"name='{year_str}' and mimeType='application/vnd.google-apps.folder' "
        f"and '{root_folder_id}' in parents and trashed = false")
    response = drive_service.files().list(q=folder_query, spaces='drive', fields='files(id, name)', pageSize=1).execute()
    folders = response.get("files", [])
    if folders:
        year_folder_id = folders[0]['id']
        print(f"📁 Found existing YEAR folder: {year_str}")
    else:
        file_metadata = {
            'name': year_str,
            'mimeType': 'application/vnd.google-apps.folder',
            'parents': [root_folder_id]
        }
        new_folder = drive_service.files().create(body=file_metadata, fields='id').execute()
        year_folder_id = new_folder.get('id')
        print(f"🆕 Created new YEAR folder: {year_str}")

    # ==== 📁 Create/Find CATEGORY Folder ====
    # Decide Technical / Non Technical here
    category = "Non Technical Jobs" if category=='Non Technical' else "Technical Jobs"
    folder_query = (
        f"name='{category}' and mimeType='application/vnd.google-apps.folder' "
        f"and '{year_folder_id}' in parents and trashed = false"
    )
    response = drive_service.files().list(q=folder_query, spaces='drive', fields='files(id, name)', pageSize=1).execute()
    folders = response.get("files", [])
    if folders:
        category_folder_id = folders[0]['id']
        print(f"📁 Found existing CATEGORY folder: {category}")
    else:
        file_metadata = {
            'name': category,
            'mimeType': 'application/vnd.google-apps.folder',
            'parents': [year_folder_id]
        }
        new_folder = drive_service.files().create(body=file_metadata, fields='id').execute()
        category_folder_id = new_folder.get('id')
        print(f"🆕 Created new CATEGORY folder: {category}")

    # ==== 📁 Create/Find COUNTRY Folder inside CATEGORY ====
    UK = 'UK' if "United+Kingdom" in country_location else 'US'
    country = "US" if "United+States" in country_location else UK
    folder_query = (
        f"name='{country}' and mimeType='application/vnd.google-apps.folder' "
        f"and '{category_folder_id}' in parents and trashed = false"
    )
    response = drive_service.files().list(q=folder_query, spaces='drive', fields='files(id, name)', pageSize=1).execute()
    folders = response.get("files", [])
    if folders:
        country_folder_id = folders[0]['id']
        print(f"📁 Found existing COUNTRY folder: {country}")
    else:
        file_metadata = {
            'name': country,
            'mimeType': 'application/vnd.google-apps.folder',
            'parents': [category_folder_id]
        }
        new_folder = drive_service.files().create(body=file_metadata, fields='id').execute()
        country_folder_id = new_folder.get('id')
        print(f"🆕 Created new COUNTRY folder: {country}")

    # ==== 📄 Find/Create Spreadsheet ====
    file_query = (
        f"name='{sheet_file_name}' and mimeType='application/vnd.google-apps.spreadsheet' "
        f"and '{country_folder_id}' in parents and trashed = false")
    response = drive_service.files().list(q=file_query, spaces='drive', fields="files(id, name)", pageSize=1).execute()
    files = response.get("files", [])
    if files:
        file_id = files[0]['id']
        spreadsheet = gspread_client.open_by_key(file_id)
        print(f"✅ Found existing spreadsheet: {sheet_file_name}")
        try:
            worksheet = spreadsheet.add_worksheet(title=sheet_tab_name, rows="1000", cols="20")
        except Exception as e:
            print(f"❌ Failed to create new worksheet: {e}")
            return
    else:
        file_metadata = {
            "name": sheet_file_name,
            "mimeType": "application/vnd.google-apps.spreadsheet",
            "parents": [country_folder_id]}
        new_file = drive_service.files().create(body=file_metadata, fields="id").execute()
        file_id = new_file.get("id")
        spreadsheet = gspread_client.open_by_key(file_id)
        print(f"🆕 Created new spreadsheet: {sheet_file_name} in {country} folder")

        worksheet = spreadsheet.sheet1
        worksheet.update_title(sheet_tab_name)

    # ==== ⬆ Upload job data ====
    try:
        df = pd.DataFrame(jobs_data)
        values = [df.columns.tolist()] + df.fillna("").astype(str).values.tolist()
        worksheet.update(range_name="A1", values=values)
        print(f"✅ Uploaded data to sheet tab: '{sheet_tab_name}'")
    except Exception as e:
        print(f"❌ Failed to update worksheet: {e}")


# def create_sheet():
#     if not jobs_data:
#         print("❌❌❌ Empty data")
#         return
#     filter_country = 'US' if 'United+States' in country_location else 'UK'
#     SCOPES = ["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/spreadsheets"]
#     sheet_file_name = f"{MONTH[datetime.now().strftime('%m')]} {filter_country}"
#     sheet_tab_name = f"{datetime.now().strftime('%d-%m-%y %I:%M %p')}"
#     root_folder_id = '1mQxuJYb-BgK9rj5-gWdA5LE5Z4D1TOIt' #'1o-UAwt-RmXf34FKxQ2f5BJTIO3ZCHhb8'  # Main root folder
#     token_filter = 'token_py.pickle'
#     # ==== Auth ====
#     creds = None
#     if os.path.exists(token_filter):
#         with open(token_filter, "rb") as token:
#             creds = pickle.load(token)
#     if not creds:
#         flow = InstalledAppFlow.from_client_secrets_file(creds_path_python, SCOPES)
#         creds = flow.run_local_server(port=0)
#         with open(token_filter, "wb") as token:
#             pickle.dump(creds, token)
#     drive_service = build('drive', 'v3', credentials=creds)
#     gspread_client = gspread.authorize(creds)
#     # ==== 📁 Create/Find YEAR Folder ====
#     year_str = datetime.now().strftime("%Y")
#     folder_query = (
#         f"name='{year_str}' and mimeType='application/vnd.google-apps.folder' "
#         f"and '{root_folder_id}' in parents and trashed = false")
#     response = drive_service.files().list(q=folder_query, spaces='drive', fields='files(id, name)',pageSize=1).execute()
#     folders = response.get("files", [])
#     if folders:
#         year_folder_id = folders[0]['id']
#         print(f"📁 Found existing YEAR folder: {year_str}")
#     else:
#         file_metadata = {
#             'name': year_str,
#             'mimeType': 'application/vnd.google-apps.folder',
#             'parents': [root_folder_id]
#         }
#         new_folder = drive_service.files().create(body=file_metadata, fields='id').execute()
#         year_folder_id = new_folder.get('id')
#         print(f"🆕 Created new YEAR folder: {year_str}")

#     # ==== 📁 Create/Find COUNTRY Folder ====
#     UK = 'UK' if "United+Kingdom" in country_location else 'US'
#     country = "US" if "United+States" in country_location else UK
#     folder_query = (
#         f"name='{country}' and mimeType='application/vnd.google-apps.folder' "
#         f"and '{year_folder_id}' in parents and trashed = false"
#     )
#     response = drive_service.files().list(q=folder_query, spaces='drive', fields='files(id, name)',pageSize=1).execute()
#     folders = response.get("files", [])
#     if folders:
#         country_folder_id = folders[0]['id']
#         print(f"📁 Found existing COUNTRY folder: {country}")
#     else:
#         file_metadata = {
#             'name': country,
#             'mimeType': 'application/vnd.google-apps.folder',
#             'parents': [year_folder_id]
#         }
#         new_folder = drive_service.files().create(body=file_metadata, fields='id').execute()
#         country_folder_id = new_folder.get('id')
#         print(f"🆕 Created new COUNTRY folder: {country}")

#     # ==== 📄 Find/Create Spreadsheet ====
#     file_query = (
#         f"name='{sheet_file_name}' and mimeType='application/vnd.google-apps.spreadsheet' "
#         f"and '{country_folder_id}' in parents and trashed = false")
#     response = drive_service.files().list(q=file_query, spaces='drive', fields="files(id, name)",pageSize=1).execute()
#     files = response.get("files", [])
#     if files:
#         file_id = files[0]['id']
#         spreadsheet = gspread_client.open_by_key(file_id)
#         print(f"✅ Found existing spreadsheet: {sheet_file_name}")

#         # === Create new tab instead of overwriting ===
#         try:
#             worksheet = spreadsheet.add_worksheet(title=sheet_tab_name, rows="1000", cols="20")
#         except Exception as e:
#             print(f"❌ Failed to create new worksheet: {e}")
#             return

#     else:
#         file_metadata = {
#             "name": sheet_file_name,
#             "mimeType": "application/vnd.google-apps.spreadsheet",
#             "parents": [country_folder_id]}
#         new_file = drive_service.files().create(body=file_metadata, fields="id").execute()
#         file_id = new_file.get("id")
#         spreadsheet = gspread_client.open_by_key(file_id)
#         print(f"🆕 Created new spreadsheet: {sheet_file_name} in {country} folder")

#         # Use first sheet and rename
#         worksheet = spreadsheet.sheet1
#         worksheet.update_title(sheet_tab_name)

#     # ==== ⬆ Upload job data ====
#     try:
#         df = pd.DataFrame(jobs_data)
#         values = [df.columns.tolist()] + df.fillna("").astype(str).values.tolist()
#         worksheet.update(range_name="A1", values=values)
#         print(f"✅ Uploaded data to sheet tab: '{sheet_tab_name}'")
#     except Exception as e:
#         print(f"❌ Failed to update worksheet: {e}")

# Run the scraper
async def main():
    await start_requests()

if __name__ == "__main__":
    asyncio.run(main())

