import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

SPREADSHEET_ID = "1me0-LIizeGePuAP-7In_lKC11MkVO_UBOyZBNFOLaGY"
RANGE_NAME = "シート1!A1:B4"


def main():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES,
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    try:
        service = build("sheets", "v4", credentials=creds)

        result = (
            service.spreadsheets()
            .values()
            .get(
                spreadsheetId=SPREADSHEET_ID,
                range=RANGE_NAME,
            )
            .execute()
        )

        values = result.get("values", [])

        if not values:
            print("データが見つかりませんでした。")
            return

        print("Googleスプレッドシートのデータ")
        print("-" * 30)

        for row in values:
            print(row)

    except HttpError as error:
        print(f"APIエラーが発生しました: {error}")


if __name__ == "__main__":
    main()