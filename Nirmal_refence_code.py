import datetime
import os
import json
import pymongo
import time
import hashlib
import traceback
import sys
import requests
from datetime import date
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from parsel import Selector
# from curl_cffi import requests
MAX_THREADS = 1

today = date.today()

#TODO:: Mongo Connection string
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "Realestate_AU_feasiblity"
COLLECTION_INPUT = "sitemaps_inputs"
COLLECTION_OUTPUT = "sitemaps_outputs"

#TODO:: Pagesave conection path
try:
    PAGESAVE_PATH = Path("D:/Sharma Danesh/Pagesave/Realestate_AU_feasiblity/product_page_data/14_10_2025")
    PAGESAVE_PATH.mkdir(parents=True, exist_ok=True)
except Exception as e:
    print(e)

#TODO:: Url headers
headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    # 'referer': 'https://www.realestate.com.au/property-apartment-nsw-mays+hill-147127840',
    'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    # 'cookie': 'Country=IN; ew_bkt=44; reauid=aff437178b2d01000101ed682e03000021270b00; KFC=htcC5Khdn0foo1YwahfoOXiYTkKKeebjvGQ0P1qf4b4=|1760362756378; split_audience=e; AMCVS_341225BE55BBF7E17F000101%40AdobeOrg=1; s_nr30=1760362758025-New; _sp_ses.2fe7=*; _sp_id.2fe7=770fad12-d5cf-416d-9881-f27c3d6fe332.1760362758.1.1760362758.1760362758.20789926-2e68-4477-ab2d-6726853a5218; s_ecid=MCMID%7C22562077053371329110448516161311053173; AMCV_341225BE55BBF7E17F000101%40AdobeOrg=179643557%7CMCIDTS%7C20375%7CMCMID%7C22562077053371329110448516161311053173%7CMCAAMLH-1760967557%7C12%7CMCAAMB-1760967557%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1760369958s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C5.5.0; s_cc=true; _gcl_au=1.1.1126084451.1760362758; _fbp=fb.2.1760362758600.856655754971018034; VT_LANG=language%3Den-US; mid=8018802084264017491; _ga_3J0XCBB972=GS2.1.s1760362759$o1$g0$t1760362759$j60$l0$h0; _ga=GA1.1.2124030813.1760362759; utag_main=v_id:0199ddcbfb420011cf40e92a46d70506f0048067007e8$_sn:1$_se:1$_ss:1$_st:1760364556936$ses_id:1760362756936%3Bexp-session$_pn:1%3Bexp-session$vapi_domain:realestate.com.au$dc_visit:1$dc_event:1%3Bexp-session$_prevpage:rea%3Abuy%3Aproperty%20details%3Bexp-1760366358021$dc_region:ap-southeast-2%3Bexp-session$adform_uid:554711832568391610%3Bexp-session; topid=REAUID:AFF437178B2D01000101ED682E03000021270B00; DM_SitId1464=1; DM_SitId1464SecId12708=1; myid5_id=ID5*8quN-p4US_4nzVnq21IpssBffdeuYZOi0hUqWOlBk9j__2jtAQdaAAEBCmhmcGYAVcaxfkhAlWSQL-HvvGvDQw; nol_fpid=jwo1j55w3ci0mdkd3wgmz3u7xolnk1760362760|1760362760073|1760362760073|1760362760073; KP_UIDz-ssn=0f68bnkMU3euwlYxtTHdLwCcgBKKXHmNlohTOH5P0lGrLyISthlBxOnNloobwtzF3N5KzId9o4gxB3zUwrDpz6rdrOvPmfCBhkTFZ2jBd3JxM1MKVYTAaGHqozZkIIr9YtsqwgriLse0scdRV7viu5gFcUsoal4DcoJHlfF8061Lncq; KP_UIDz=0f68bnkMU3euwlYxtTHdLwCcgBKKXHmNlohTOH5P0lGrLyISthlBxOnNloobwtzF3N5KzId9o4gxB3zUwrDpz6rdrOvPmfCBhkTFZ2jBd3JxM1MKVYTAaGHqozZkIIr9YtsqwgriLse0scdRV7viu5gFcUsoal4DcoJHlfF8061Lncq; QSI_HistorySession=https%3A%2F%2Fwww.realestate.com.au%2Fproperty-apartment-nsw-mays%2Bhill-147127840~1760362771915',
}

proxy = {
   "http": 'http://f42a5b59aec3467e97a8794c611c436b91589634343:super=false@proxy.scrape.do:8080',
   "https": 'http://f42a5b59aec3467e97a8794c611c436b91589634343:super=false@proxy.scrape.do:8080',
}

final_result = []

def clean_json(raw_data):
    raw_data = raw_data.replace('window.ArgonautExchange=', '').strip(';')
    raw_data = json.loads(raw_data)['resi-property_listing-experience-web']['urqlClientCache']
    raw_data = json.loads(raw_data)
    key = list(raw_data.keys())
    return json.loads(raw_data[key[0]]['data'])

def pagesave_portion(join_path, fetch_Product_URL):
    try:
        attempts = 0
        max_attempts = 3
        my_selector = ''

        while attempts < max_attempts and not my_selector:
            try:
                response = requests.get(url=fetch_Product_URL,
                                        headers=headers,
                                        proxies=proxy,
                                        verify=False,
                                        )
                if response.status_code == 200 and ("ArgonautExchange" in response.text):
                    try:
                        with open(join_path, "w", encoding="utf-8") as file:
                            file.write(response.text)
                        my_selector = response.text
                    except Exception as e:
                        print(f"File write error: {e}")
            except Exception as e:
                print(f"Request error: {e}")
            attempts += 1
            if not my_selector:
                time.sleep(2)
        return my_selector
    except Exception as e:
        return ""

def process_task(task):
    url = task.get("url", "")
    property_type = task.get("property_type", "")
    min_price = task.get("min_price", "")
    max_price = task.get("max_price", "")
    Bedroom = task.get("Bedroom", "")
    Bathroom = task.get("Bathroom", "")
    types = task.get("types", "")
    fetch_Product_ID = url.split('-')[-1]
    page_name = f"{fetch_Product_ID}.html"
    join_path = PAGESAVE_PATH / page_name

    my_selector = ""
    if os.path.exists(join_path):
        try:
            with open(join_path, "r", encoding="utf-8") as f:
                my_selector = f.read()
        except Exception as e:
            print(f"Error reading saved file {join_path}: {e}")
    else:
        my_selector = pagesave_portion(join_path, url)

    if not my_selector:
        print(f"Failed to retrieve or load page content for URL: {url}")
        return

    if "ArgonautExchange" not in my_selector:
        print(f"ArgonautExchange script not found in page: {url}")
        return

    json_data = None
    try:
        my_common_selector = Selector(text=my_selector)
        contains_json = my_common_selector.xpath('//script[contains(text(), "window.ArgonautExchange=")]/text()').get()
        if not contains_json:
            raise ValueError("Script tag with ArgonautExchange not found")
        json_data = clean_json(contains_json)
    except Exception as e:
        print(f"Error parsing JSON from page {url}: {e}")
        return

    item = {}
    try:
        # Basic fields
        r_date_scraped = today.strftime("%d-%m-%Y")
        item['r_date_scraped'] = r_date_scraped
        item['r_date_added'] = "N/A"
        item['Location'] = "Australia"
        item['r_id'] = f"r_{fetch_Product_ID}"
        item['r_url'] = url
        item['r_price_min'] = min_price
        item['r_price_max'] = max_price

        # Price exact & display
        try:
            main_price = json_data.get("details", {}).get("trackingData", "{}")
            main_price_json = json.loads(main_price) if isinstance(main_price, str) else main_price
            r_price_exact = main_price_json.get("listing", {}).get("data", {}).get("marketing_price_range", "N/A")
            item['r_price_exact'] = r_price_exact
            item['r_price_display_field'] = r_price_exact
        except Exception as e:
            print(f"Error parsing price data: {e}")
            item['r_price_exact'] = "N/A"
            item['r_price_display_field'] = "N/A"

        # Property metadata from input
        item['r_property_type'] = property_type
        item['r_bathrooms'] = Bathroom
        item['r_bedrooms'] = Bedroom

        # Carspaces
        try:
            r_carspaces = json_data.get("details", {}).get("relatedListings", {}).get("items", [{}])[0].get("generalFeatures", {}).get("parkingSpaces", {}).get("value", "N/A")
            item['r_carspaces'] = r_carspaces
        except:
            item['r_carspaces'] = "N/A"

        # Land size
        try:
            r_land_size = json_data.get("details", {}).get("listing", {}).get("propertySizes", {}).get("land", {}).get("displayValue", "N/A")
            item['r_land_size'] = r_land_size
        except:
            item['r_land_size'] = "N/A"

        # Address fields
        try:
            addr = json_data.get("details", {}).get("listing", {}).get("address", {}).get("display", {})
            item['r_display_address'] = addr.get("fullAddress", "N/A")
            item['r_street_address'] = addr.get("shortAddress", "N/A")
        except:
            item['r_display_address'] = "N/A"
            item['r_street_address'] = "N/A"

        item['r_unit_number'] = "N/A"
        item['r_street_number'] = "N/A"

        try:
            listing_addr = json_data.get("details", {}).get("listing", {}).get("address", {})
            item['r_state'] = listing_addr.get("state", "N/A")
            item['r_suburb'] = listing_addr.get("suburb", "N/A")
        except:
            item['r_state'] = "N/A"
            item['r_suburb'] = "N/A"

        # Agency & agent info
        try:
            media_group = json_data.get("components", {}).get("details", {}).get("components", {}).get("MediaOverviewComponent", {}).get("component", {}).get("mediaOverviewGroups", [])
            if len(media_group) > 3 and len(media_group[3].get("items", [])) > 0:
                agency_item = media_group[3]["items"][0]
                item['r_agency_name'] = agency_item.get("agencyName", "N/A")
                item['r_agent_primary_name'] = agency_item.get("agentAvatars", [{}])[0].get("name", "N/A")
                item['r_agent_primary_id'] = agency_item.get("agentProfileId", "N/A")
                item['r_agency_profile_url'] = agency_item.get("profileUrl", "N/A")
                item['r_agent_primary_images'] = agency_item.get("agentAvatars", [{}])[0].get("templatedUrl", "N/A")
            else:
                item['r_agency_name'] = "N/A"
                item['r_agent_primary_name'] = "N/A"
                item['r_agent_primary_id'] = "N/A"
                item['r_agency_profile_url'] = "N/A"
                item['r_agent_primary_images'] = "N/A"
        except Exception as e:
            print(f"Error extracting agency/agent info: {e}")
            item['r_agency_name'] = "N/A"
            item['r_agent_primary_name'] = "N/A"
            item['r_agent_primary_id'] = "N/A"
            item['r_agency_profile_url'] = "N/A"
            item['r_agent_primary_images'] = "N/A"

        # Inspection times (first only)
        try:
            inspections = json_data.get("details", {}).get("listing", {}).get("inspectionTimes", {}).get("groupedByDay", [])
            if inspections and len(inspections) > 0:
                first_day = inspections[0]
                item['r_inspection_first_date'] = first_day.get("day", {}).get("display", {}).get("longDate", "N/A")
                times = first_day.get("times", [])
                item['r_inspection_first_time'] = times[0].get("display", {}).get("time", "N/A") if times else "N/A"
            else:
                item['r_inspection_first_date'] = "N/A"
                item['r_inspection_first_time'] = "N/A"
        except:
            item['r_inspection_first_date'] = "N/A"
            item['r_inspection_first_time'] = "N/A"

        # Auction
        item['r_auction_date'] = "N/A"
        item['r_auction_time'] = "N/A"

        # Postcode (fallback path)
        try:
            postcode = json_data.get("components", {}).get("details", {}).get("components", {}).get("InspectionsComponent", {}).get("component", {}).get("content", {}).get("address", {}).get("postcode", "N/A")
            item['r_postcode'] = postcode
        except:
            item['r_postcode'] = "N/A"

        # Geo
        try:
            geocode = json_data.get("details", {}).get("listing", {}).get("address", {}).get("display", {}).get("geocode", {})
            item['r_latitude'] = geocode.get("latitude", "N/A")
            item['r_longitude'] = geocode.get("longitude", "N/A")
        except:
            item['r_latitude'] = "N/A"
            item['r_longitude'] = "N/A"

        item['r_floor_plan'] = "N/A"

        # Agent contact
        try:
            listers = json_data.get("details", {}).get("listing", {}).get("listers", [])
            if listers:
                primary = listers[0]
                item['r_agent_primary_mobile_number'] = primary.get("phoneNumber", {}).get("display", "N/A")
            else:
                item['r_agent_primary_mobile_number'] = "N/A"
        except:
            item['r_agent_primary_mobile_number'] = "N/A"

        try:
            item['r_agency_id'] = json_data.get("details", {}).get("listing", {}).get("listingCompany", {}).get("id", "N/A")
        except:
            item['r_agency_id'] = "N/A"

        item['r_area'] = "N/A"
        item['r_region'] = "N/A"

        # Headlines
        try:
            highlights = json_data.get("components", {}).get("details", {}).get("components", {}).get("PropertyHighlightsComponent", {}).get("component", {}).get("propertyHighlights", [])
            headlines = [h.get("headline", "") for h in highlights if h.get("headline")]
            item['r_headline'] = "#||#".join(headlines) if headlines else "N/A"
        except:
            item['r_headline'] = "N/A"

        # Description
        try:
            item['r_summary_description'] = json_data.get("components", {}).get("details", {}).get("components", {}).get("PropertyDescriptionComponent", {}).get("component", {}).get("summary", "N/A")
        except:
            item['r_summary_description'] = "N/A"

        # Sold info
        item['r_is_sold_price'] = "N/A"
        item['r_is_sold_date'] = "N/A"
        item['r_is_rural'] = "N/A"
        item['r_agent_primary_email'] = "N/A"

        # Additional inspection slots (all N/A as per your original)
        for key in [
            'r_inspection_second_date', 'r_inspection_second_time',
            'r_inspection_third_date', 'r_inspection_third_time',
            'r_inspection_fourth_date', 'r_inspection_fourth_time',
            'r_inspection_x_date', 'r_inspection_x_time'
        ]:
            item[key] = "N/A"

        # Secondary agent (if exists)
        try:
            listers = json_data.get("details", {}).get("listing", {}).get("listers", [])
            if len(listers) > 1:
                secondary = listers[1]
                item['r_agent_secondary_id'] = secondary.get("id", "N/A")
                item['r_agent_secondary_name'] = secondary.get("name", "N/A")
                item['r_agent_secondary_images'] = secondary.get("photo", {}).get("templatedUrl", "N/A")
                item['r_agent_secondary_mobile_number'] = secondary.get("phoneNumber", {}).get("display", "N/A")
            else:
                item['r_agent_secondary_id'] = "N/A"
                item['r_agent_secondary_name'] = "N/A"
                item['r_agent_secondary_images'] = "N/A"
                item['r_agent_secondary_mobile_number'] = "N/A"
        except:
            item['r_agent_secondary_id'] = "N/A"
            item['r_agent_secondary_name'] = "N/A"
            item['r_agent_secondary_images'] = "N/A"
            item['r_agent_secondary_mobile_number'] = "N/A"

        item['r_agent_secondary_email'] = "N/A"
        item['r_agent_tertiary_id'] = "N/A"
        item['r_agent_tertiary_name'] = "N/A"
        item['r_agent_tertiary_images'] = "N/A"
        item['r_agent_tertiary_mobile_number'] = "N/A"
        item['r_agent_tertiary_email'] = "N/A"

        # Agency brand icon
        try:
            media_group = json_data.get("components", {}).get("details", {}).get("components", {}).get("MediaOverviewComponent", {}).get("component", {}).get("mediaOverviewGroups", [])
            if len(media_group) > 3 and len(media_group[3].get("items", [])) > 1:
                item['r_agency_brand_image_icon'] = media_group[3]["items"][1].get("templatedLogoUrl", "N/A")
            else:
                item['r_agency_brand_image_icon'] = "N/A"
        except:
            item['r_agency_brand_image_icon'] = "N/A"

        # Listing images
        try:
            images = json_data.get("details", {}).get("listing", {}).get("media", {}).get("images", [])
            img_list = [img.get("templatedUrl", "").replace("{size}", "360x270") for img in images if img.get("templatedUrl")]
            item['r_listing_images'] = img_list if img_list else "N/A"
        except:
            item['r_listing_images'] = "N/A"

        item['r_listing_date'] = "N/A"

        # Last updated
        try:
            item['r_last_updated_date'] = json_data.get("details", {}).get("listingMetrics", {}).get("pageViews", {}).get("lastUpdated", {}).get("value", "N/A")
        except:
            item['r_last_updated_date'] = "N/A"

        item['r_project_id'] = "N/A"
        item['r_is_new'] = "N/A"

        # === SCHOOL DATA ===
        try:
            from curl_cffi import requests as curl_requests
            params = {
                'lat': item['r_latitude'],
                'lon': item['r_longitude'],
                'count': '5',
            }
            if item['r_latitude'] != "N/A" and item['r_longitude'] != "N/A":
                School_response = curl_requests.get(
                    'https://school-service.realestate.com.au/closest_by_type',
                    params=params,
                    headers=headers,
                    impersonate="chrome120",
                    timeout=10
                )
                if School_response.status_code == 200:
                    school_json = School_response.json()
                    schools = school_json.get("all", [])
                else:
                    schools = []
            else:
                schools = []
        except Exception as e:
            print(f"School API error for {url}: {e}")
            schools = []

        # Helper to safely get school field
        def get_school_field(school_list, idx, field_path, default="N/A"):
            if idx >= len(school_list):
                return default
            school = school_list[idx]
            keys = field_path.split(".")
            val = school
            for k in keys:
                if isinstance(val, dict):
                    val = val.get(k, {})
                else:
                    return default
            return val if val != {} else default

        # Populate school fields
        for i in range(5):
            prefix = f"r_nals_school_{['one','two','three','four','five'][i]}_"
            if i < len(schools):
                item[prefix + "name"] = get_school_field(schools, i, "name")
                item[prefix + "type"] = get_school_field(schools, i, "school_type")
                item[prefix + "sector"] = get_school_field(schools, i, "sector")
                item[prefix + "distance"] = get_school_field(schools, i, "distance.value")
            else:
                item[prefix + "name"] = "N/A"
                item[prefix + "type"] = "N/A"
                item[prefix + "sector"] = "N/A"
                item[prefix + "distance"] = "N/A"

        # Nearby landmark school (first school street)
        if schools:
            item['r_nearby_area_landmark_school'] = get_school_field(schools, 0, "address.street")
        else:
            item['r_nearby_area_landmark_school'] = "N/A"

        final_result.append(item)

    except Exception as e:
        exc_type, exc_value, exc_tb = sys.exc_info()
        tb = traceback.extract_tb(exc_tb)[-1]
        print(f"Critical error processing {url}")
        print(f"Error in file: {tb.filename}")
        print(f"Error on line: {tb.lineno}")
        print(f"In function: {tb.name}")
        print(f"Exception: {e}")

def main():
    # max_worker = 1
    # urls = ["https://www.realestate.com.au/property-apartment-nsw-mays+hill-146232432"]
    #
    # with ThreadPoolExecutor(max_workers=max_worker) as executor:
    #     results = list(executor.map(process_task, set(urls)))
    client = pymongo.MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection_ip = db[COLLECTION_INPUT]
    pending_tasks = list(collection_ip.find({"status": "Pending"}))

    if not pending_tasks:
        print("No pending tasks found.")
        return

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = []
        for task in pending_tasks:
            future = executor.submit(process_task, task)
            futures.append(future)

        for future in as_completed(futures):
            try:
                future.result()
            except Exception as e:
                print(f"Error processing task: {e}")

    print("All tasks completed.")

if __name__ == "__main__":
    main()

    import pandas as pd
    OUTPUT_FILE = f"Realestate_sample_N_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df = pd.DataFrame(final_result)
    df.to_excel(OUTPUT_FILE, index=False)
    print(f"📁 Excel saved: {OUTPUT_FILE}")