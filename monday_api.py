import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MONDAY_API_KEY")

URL = "https://api.monday.com/v2"

HEADERS = {
    "Authorization": API_KEY,
    "Content-Type": "application/json"
}


def load_boards_data():

    query = """
    {
      boards(ids:[5030221790,5030221845]){
        id
        name
        items_page(limit:500){
          items{
            id
            name
            column_values{
              column{
                title
              }
              text
            }
          }
        }
      }
    }
    """

    response = requests.post(
        URL,
        json={"query": query},
        headers=HEADERS
    )

    data = response.json()

    deals_df = pd.DataFrame()
    workorders_df = pd.DataFrame()

    for board in data["data"]["boards"]:

        rows = []

        for item in board["items_page"]["items"]:

            row = {"Item": item["name"]}

            for col in item["column_values"]:
                row[col["column"]["title"]] = col["text"]

            rows.append(row)

        df = pd.DataFrame(rows)

        if board["name"] == "Deal funnel Data":
            deals_df = df

        elif board["name"] == "Work_Order_Tracker Data":
            workorders_df = df

    return deals_df, workorders_df


if __name__ == "__main__":

    deals, workorders = load_boards_data()

    print("\n========== DEALS ==========")
    print(deals.head())

    print("\nRows:", len(deals))

    print("\n========== WORK ORDERS ==========")
    print(workorders.head())

    print("\nRows:", len(workorders))