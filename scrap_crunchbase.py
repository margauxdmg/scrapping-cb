import requests
import csv
import time
import os

# -----------------------------------------------------
# CONFIG
# -----------------------------------------------------

CRUNCHBASE_URL = "https://www.crunchbase.com/v4/data/searches/funding_rounds"

# Colle ici ton cookie récupéré dans Network -> Request Headers
HEADERS = {
    "accept": "application/json",
    "content-type": "application/json",
    "cookie": 'cb_analytics_consent=granted; cid=CigOGGkfUr2BhwAkBRhCAg==; featureFlagOverride=%7B%7D; profile_v3_opt_in=true; _gcl_au=1.1.880635779.1763660479; _gid=GA1.2.414513885.1763660479; _fbp=fb.1.1763660479764.694705297522247974; g_state={"i_l":0,"i_ll":1763683289981}; _mkto_trk=id:976-JJA-800&token:_mch-crunchbase.com-cfb04c4fc031bd7d39f186feac9c2d18; _gd_svisitor=16102817543501000f182568e20300009f020100; _an_uid=1452910096405292924; _gd_visitor=be2d02c8-3e87-473e-8a9e-89cbe10073a8; _hp2_props.973801186=%7B%22Logged%20In%22%3Atrue%2C%22Pro%22%3Atrue%2C%22cbPro%22%3Atrue%7D; _hp2_id.973801186=%7B%22userId%22%3A%227303353116131756%22%2C%22pageviewId%22%3A%222086149493345325%22%2C%22sessionId%22%3A%221954236431570052%22%2C%22identity%22%3A%22margaux%40deeptime.io%22%2C%22trackerVersion%22%3A%224.0%22%2C%22identityField%22%3Anull%2C%22isIdentified%22%3A1%7D; fs_uid=#BA8KZ#95db8fce-ece2-4d33-9a07-699cff62411c:97ffb66f-ee7d-4aae-824f-d1227b5f76fa:1763757297218::1#2c1828d4#/1795232121; OptanonConsent=isGpcEnabled=0&datestamp=Fri+Nov+21+2025+12%3A51%3A16+GMT-0800+(heure+normale+du+Pacifique+nord-am%C3%A9ricain)&version=202304.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0001%3A1%2CC0002%3A1%2CC0003%3A1%2CC0004%3A1&consentId=cfc6319d-d765-474d-9a1e-1924bb969921&interactionCount=0&AwaitingReconsent=false; _uetsid=1f190e30c63811f08094d9f147a2daac; _uetvid=a547bf30206d11f0b919dd68d0605dbe; _ga=GA1.2.235901291.1763660479; __q_state_1sbR5RPVKBJ8nCw6=eyJ1dWlkIjoiMGE0N2QwMTYtZGQwNy00YTliLWE3Y2YtNWNiZDQ1NjJiYWIyIiwiY29va2llRG9tYWluIjoiY3J1bmNoYmFzZS5jb20iLCJtZXNzZW5nZXJFeHBhbmRlZCI6bnVsbCwicHJvbXB0RGlzbWlzc2VkIjpmYWxzZSwiY29udmVyc2F0aW9uSWQiOiIxNzg5OTAxMDQ2MTg3MzcwMDQ3In0=; trustcookie=eyJraWQiOiJjcnVuY2hiYXNlIiwiYWxnIjoiUlMyNTYifQ.eyJqdGkiOiJlOTNmZTRhYi1lYmFlLTRlZGEtOWZkMy0xNWNmMzI0Mzk1NmMiLCJpc3MiOiJ1c2Vyc2VydmljZV8xNzRkNTM3NF8xIiwic3ViIjoiMjhjNjkyNDMtMmE5MS00YzVhLWJkOWEtOGI4ZWY1ODM3MDYyIiwiZXhwIjoxNzYzODQ4MzYwLCJpYXQiOjE3NjM3NjE5NjAsInNjciI6NTB9.KGVTYsZeVejJZnEXeNnAqwqhcpPGdms4buUevj2mbvYpXVu7roe63k0JEK371xNYlJsvnYhn_Ut0-9LVP4ij4QSbXjbVOB9llEt1hZYUQutOmV2ZAL2JopTrDlUSf_rXIF5fhYiL8R7T6uppGkCki0MU1KWdZpSBxxgPyeb5EpfkfZaB1d8iAQqjD1JzMAYudhcHK0kLpWscVWcCDSn-2ZWTN5I8_XJmTUzL7ege_cdK6x6X54VAGfHDMrLkIwSwN0jehvuY_pjmiOzLQpwU5bz_E4TKjcsQoVfBVrwMuVFg2nGicJbU77qDGdh_vWSX7XaIB1VobdBFvZnIll_tZQ; authcookie=eyJhbGciOiJIUzUxMiJ9.eyJqdGkiOiJlOTNmZTRhYi1lYmFlLTRlZGEtOWZkMy0xNWNmMzI0Mzk1NmMiLCJpc3MiOiJ1c2Vyc2VydmljZV8xNzRkNTM3NF8xIiwic3ViIjoiMjhjNjkyNDMtMmE5MS00YzVhLWJkOWEtOGI4ZWY1ODM3MDYyIiwiZXhwIjoxNzYzNzYyMjYwLCJpYXQiOjE3NjM3NjE5NjAsInByaXZhdGUiOiJYQW1UU3NleXp1bFo1bkROQU55STkwaEFMZFVUaUlCcEswZU1BZE1ja3ZYbGRVSDdvRlg2T2N3Q0YvK0dHL1U1TTFhL3lvdGxsYStwanR2U3d1ay80WE55TEpnRzJMNHJ2WlMxWUp3MFRHZ1pBaUVxaE5TcFhQd2Fwem1oZ3RmMmNYb3ArQ0dKNURBSjVqREpYR1o3dUZtNXAwZUs5Uk1pTUFBWHo5SitVTXVwbURtc0Y0WGpFREptZGVWTU1OM1Rza0NsajV0WVNwSmJyS3B0eU5Ec21lZjhhTzBoUCtJbzZFYXlta0VZTXk0MjlENE1xQjJqb29qbTJtTjRVUDFaSXVKRXlWckN3ZHAwc0xDMkMxanpPUHU0VnNXbSs1Qjk5NW8rckRhMVo1d3RQYzhla3VCbER1LzlpekY1RHNKeFFnQUpubDdmUWtKTjgxZFZOL01aTXZNRm81a0RaNkZLTWthWFVaNDlOY0cyWk1SUGxkNm1BN25ibTh5MFFLWnRSOGhUQS9kUnFvU0NMdTIzSXNJTmYyd3ZxQlFmSmN5SERkSjlEczNFaTBlb3lxMnQ3dFVadUJCclE4NUYxR1NhdUNSMUhJWUVTL1BmcTVESEhXWE1tZkEwRXNXbmtKTDZ2Yzd1RlFqQzRKbTN3aTF6NG92bmMzQWw2S1hCRlhVR1ZKQnZFdXhiSHFWWVFMVFBWeEx4clBWanozVDA4SktRcSszOFE3NUJaU09RdEIvS0RFWEZFclRJY3JkcDc5OTdpdExacFp4MXhhRXFuNUtLQk52UXVHbjIxM3VxQU9ybW5DMFdmT3pPOTAyNy9YR1RydTVQeWFOeUExektvUFBIQXNwV2RBdFdSUHlreThXcHZ4VFNzd2g1YUgzQzRING1yc3B4RURCWGtMR2RoOXZMKzZrMEFZSEE2OXowVWhHSW9pZ1Bjd1dJU0p1elg5bkVaazE3bWZFN3M5Y241ek5PTnlHcVRySFZ5UUQ1a2tRSy9DdGpxbDNZbXlKT1RqRks0Z2o3TVI4MW9veVAyT2h4akFQOEhpUHBQc2xaYXJTcmNLRUNZYVRJcXR3Ry9YS0hHZmx4RVNyOFhDeEFjMlhBQzJNZFh6aEpuM0UyU0V0T1Z6eFNBOVVTVkVycnc1ZFVkTE9yZ1pna0xRaWk4YXA1YXorS0dxSWJmdTIwb3YvOVd1R2c0TjJZWHpOYkpxb3I4VEdER0ptZUxKUS9QSTl4UVdmT1BxVUJzUHRFODNLcGM5eWR6THpLeStCYmlBNnRXa0JDbFM5TUtQYmF5dktCTVYrcmpydCtZTm91L1ZUT3h4cnM5SU95a2VBWUptVHZxSCs1ak1IbFVPbC84ZHhRM3ZhZmQyUmRGMWdySVBrSFFMMHVNNFRZaUxqRkZ6RmovWjBNZ0ZuYmRpT2gxY3A2SjZMWEtiaUlTb01yNlFlTkF1QVh1dmhYekxlbXh4dERIenJlcDFlTEhJMWEvRWN1M1BjbXltOWxkNUlYdGROQ2RJSjZrUGVPRGlNeForR1QiLCJwdWJsaWMiOnsic2Vzc2lvbl9oYXNoIjoiMTI1MzYwMDY0MSJ9fQ.q2ysL3L_61zr14BLaFN-4rimUZEQp8YUoGQ9aDmaINHJ4Kn3T5Y5fnD-zqajgefsviDCNpI51UCAY64yJVX_zA; _ga_97DKWJJNRK=GS2.1.s1763761961$o9$g0$t1763761961$j60$l0$h0; _ga_PGHC4BDGLM=GS2.1.s1763761961$o9$g0$t1763761961$j60$l0$h0; cf_clearance=gTweAN921dfSMPlvvSO_yNC.K1QnuXw2_Cp5PejUKk0-1763761962-1.2.1.1-bdLlNdio2BV0Ab.MIWrB0p4WYRIC93KBpvG5SZuxsiC7XYqk44SiZBr1hFx_rjaiY9jsDis4th2ZYp_zvamBOPsYWYYdZoz1FDeZ20h1wBabzbT7Qz57a9HNuU5FSteANXFsu1uSxHQm0YbW4ohq.cvAmlghkZLn.8WmizDeTFMO.3jTU7c4vfUhWzumKHFDsUTgBzA9QxHYgCYEbREXrVQnFFt..gMSmPpcFi4IqhQ; __cf_bm=0IysMwrqBgZc0BGnk1Om6eXPrMH3yg9oqhhcBrOFcPY-1763761962-1.0.1.1-ZeFs4kjz0OSoCK2Z8xqfwudMMbL2mtbxtZvKT6kokbTh0rwyJd2TIkkp75zlpvizmzwu0j8F60mrSLscAFM7y1Hkk4AMt3dKkw.zYJt1QA4',
    "user-agent": "Mozilla/5.0",
    "origin": "https://www.crunchbase.com",
    "referer": "https://www.crunchbase.com/",
}

VC_FILE = "vc_uuids.txt"

# -----------------------------------------------------
# FONCTION : récupère tous les deals d’un VC
# -----------------------------------------------------

def fetch_deals_for_investor(uuid):
    all_deals = []
    last_id = None
    
    while True:
        payload = {
            "field_ids": [
                "identifier",
                "investor_identifiers",
                "funded_organization_identifier",
                "investment_type",
                "money_raised",
                "announced_on"
            ],
            "order": [
                {
                    "field_id": "announced_on",
                    "sort": "desc"
                }
            ],
            "query": [
                {
                    "type": "predicate",
                    "field_id": "investor_identifiers",
                    "operator_id": "includes",
                    "values": [uuid],
                    "include_nulls": False
                }
            ],
            "limit": 50,
        }
        
        if last_id:
            payload["after_id"] = last_id

        response = requests.post(CRUNCHBASE_URL, json=payload, headers=HEADERS)
        response.raise_for_status()
        data = response.json()
        
        entities = data.get("entities", [])
        if not entities:
            break
            
        all_deals.extend(entities)
        
        # Pagination logic: check if we got a full page, if so, try next
        # In some CB endpoints, the last entity's uuid is the cursor, or there is a specific cursor field.
        # For this endpoint, usually 'after_id' works with the last item's identifier.
        if len(entities) < 50:
            break
            
        last_id = entities[-1].get("uuid") # Assuming uuid is the cursor, or try "identifier" -> "uuid"
        if not last_id:
             # Fallback if uuid is not at top level
             last_id = entities[-1].get("properties", {}).get("identifier", {}).get("uuid")
        
        print(f"      ... fetching next page (total so far: {len(all_deals)})")
        time.sleep(1) # Be nice to the API

    return all_deals


# -----------------------------------------------------
# SCRAPE TOUT
# -----------------------------------------------------

def main():
    if not os.path.exists(VC_FILE):
        print(f"❌ Error: File {VC_FILE} not found.")
        return

    with open(VC_FILE, "r") as f:
        vc_funds = [line.strip() for line in f if line.strip()]

    existing_deal_ids = set()
    output_file = "crunchbase_funding_rounds.csv"
    
    if os.path.exists(output_file):
        try:
            with open(output_file, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if "deal_id" in row:
                        existing_deal_ids.add(row["deal_id"])
            print(f"ℹ️  Loaded {len(existing_deal_ids)} existing deals from CSV.")
        except Exception as e:
            print(f"⚠️  Warning: Could not read existing CSV: {e}")

    all_rows = []

    for uuid in vc_funds:
        print(f"➡️ Scraping deals for investor {uuid} ...")
        try:
            deals = fetch_deals_for_investor(uuid)
            print(f"   → Found {len(deals)} deals")

            new_deals_count = 0
            for d in deals:
                props = d.get("properties", {})
                deal_id = props.get("identifier", {}).get("value")
                
                if deal_id in existing_deal_ids:
                    continue
                
                # Extract money raised safely
                money_raised_data = props.get("money_raised", {})
                money_raised_val = money_raised_data.get("value") if isinstance(money_raised_data, dict) else money_raised_data
                money_raised_currency = money_raised_data.get("currency") if isinstance(money_raised_data, dict) else ""
                
                money_str = f"{money_raised_val} {money_raised_currency}".strip() if money_raised_val else ""

                all_rows.append({
                    "vc_uuid": uuid,
                    "deal_id": deal_id,
                    "company": props.get("funded_organization_identifier", {}).get("value"),
                    "round_type": props.get("investment_type"),
                    "money_raised": money_str,
                    "date": props.get("announced_on"),
                    "investors": props.get("investor_identifiers"),
                })
                existing_deal_ids.add(deal_id) # Add to set to prevent dupes in same run
                new_deals_count += 1
            
            print(f"   → Added {new_deals_count} new deals (skipped {len(deals) - new_deals_count} duplicates)")

            time.sleep(1)

        except Exception as e:
            print(f"   ❌ Error scraping {uuid}: {e}")

    # -----------------------------------------------------
    # EXPORT CSV
    # -----------------------------------------------------

    if all_rows:
        file_exists = os.path.exists(output_file)
        mode = "a" if file_exists else "w"
        
        with open(output_file, mode, newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=all_rows[0].keys())
            if not file_exists:
                writer.writeheader()
            writer.writerows(all_rows)

        action = "Appended" if file_exists else "Exported"
        print(f"\n✅ DONE! {action} {len(all_rows)} new rows to {output_file}")
    else:
        print("\n⚠️ No new data found. CSV not updated.")

if __name__ == "__main__":
    main()