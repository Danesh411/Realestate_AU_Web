import datetime
import os
import json
import pymongo
import time
import pydash as _
import hashlib
import traceback
import sys
import requests
from datetime import date
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from parsel import Selector
# from curl_cffi import requests
MAX_THREADS = 5

today = date.today()

#TODO:: Mongo Connection string
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "Realestate_AU_feasiblity"
COLLECTION_INPUT = "sitemaps_inputs"
COLLECTION_OUTPUT = "sitemaps_outputs"

#TODO:: Pagesave conection path
try:
    PAGESAVE_PATH = Path("D:/Sharma Danesh/Pagesave/Realestate_AU_feasiblity/product_page_data/15_10_2025")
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
    # property_type = task.get("property_type", "")
    # min_price = task.get("min_price", "")
    # max_price = task.get("max_price", "")
    # Bedroom = task.get("Bedroom", "")
    # Bathroom = task.get("Bathroom", "")
    # types = task.get("types", "")
    fetch_Product_ID = url.split('-')[-1]
    page_name = f"{fetch_Product_ID}.html"
    join_path = PAGESAVE_PATH / page_name

    if os.path.exists(join_path):my_selector = open(join_path, "r", encoding="utf-8").read()
    else:my_selector = pagesave_portion(join_path, url)

    if my_selector:
        try:
            if "ArgonautExchange" in my_selector:
                my_common_selector = Selector(text=my_selector)
                contains_json = my_common_selector.xpath('//script[contains(text(), "window.ArgonautExchange=")]/text()').get()
                json_data = clean_json(contains_json)
        except Exception as e:
            print(e)


        try:
            item = {}

            #TODO::r_date_scraped
            try:
                r_date_scraped = today.strftime("%d-%m-%Y")
            except:r_date_scraped = 'N/A'
            item['r_date_scraped'] = r_date_scraped

            #TODO::r_date_added
            r_date_added = "N/A"
            item['r_date_added'] = r_date_added

            #TODO::Location
            item['Location'] = "Australia"

            #TODO::r_id
            item['r_id'] = f"r_{fetch_Product_ID}"

            #TODO::r_url
            item['r_url'] = url


            #TODO:: price section .....
            main_price_check = json_data.get("details").get("trackingData")
            main_price_json = json.loads(main_price_check)

            #TODO::r_price_min
            r_price_min_check = main_price_json.get("listing").get("data").get("price")
            item['r_price_min'] = r_price_min_check.split("-")[0].strip() if "-" in r_price_min_check else r_price_min_check
            # item['r_price_min'] = min_price

            #TODO::r_price_max
            r_price_max_check = main_price_json.get("listing").get("data").get("price")
            item['r_price_max'] = r_price_max_check.split("-")[-1].strip() if "-" in r_price_max_check else r_price_max_check
            # item['r_price_max'] = max_price

            #TODO::r_price_exact
            r_price_exact = main_price_json.get("listing").get("data").get("marketing_price_range")
            item['r_price_exact'] = r_price_exact

            #TODO::r_price_display_field
            r_price_display_field = main_price_json.get("listing").get("data").get("marketing_price_range")
            item['r_price_display_field'] = r_price_display_field

            #TODO::r_property_type
            try:
                # r_property_type = json_data.get("details",{}).get("relatedListings",{}).get("items",[])[0].get("propertyType",{}).get("display","N/A")
                r_property_type = json_data.get("details").get("listing").get("propertyType").get("display")
            except:
                r_property_type = "N/A"
            item['r_property_type'] = r_property_type

            #TODO::r_bathrooms
            # r_bathrooms = json_data.get("details",{}).get("relatedListings",{}).get("items",[])[0].get("generalFeatures",{}).get("bathrooms",{}).get("value","N/A")
            r_bathrooms = _.get(json_data,'details.listing.generalFeatures.bathrooms.value',"N/A")
            item['r_bathrooms'] = r_bathrooms


            #TODO::r_bedrooms
            # r_bedrooms = json_data.get("details",{}).get("relatedListings",{}).get("items",[])[0].get("generalFeatures",{}).get("bedrooms",{}).get("value","N/A")
            r_bedrooms = _.get(json_data, 'details.listing.generalFeatures.bedrooms.value', "N/A")
            item['r_bedrooms'] = r_bedrooms

            #TODO::r_carspaces
            try:
                r_carspaces = json_data.get("details",{}).get("relatedListings",{}).get("items",[])[0].get("generalFeatures",{}).get("parkingSpaces",{}).get("value","N/A")
                item['r_carspaces'] = r_carspaces
            except:item['r_carspaces'] = "N/A"

            #TODO::r_land_size
            try:r_land_size = json_data.get("details",{}).get("listing",{}).get("propertySizes",{}).get("land","").get("displayValue","N/A")
            except:r_land_size = "N/A"
            item['r_land_size'] = r_land_size

            #TODO::r_display_address
            try:
                r_display_address = json_data.get("details",{}).get("listing",{}).get("address",{}).get("display",{}).get("fullAddress","N/A")
            except:r_display_address = "N/A"
            item['r_display_address'] = r_display_address

            #TODO::r_street_address
            try:
                r_street_address = json_data.get("details",{}).get("listing",{}).get("address",{}).get("display",{}).get("shortAddress","N/A")
            except:r_street_address = "N/A"
            item['r_street_address'] = r_street_address

            #TODO::r_unit_number
            item['r_unit_number'] = "N/A"

            #TODO::r_street_number
            r_street_number = "N/A"
            item['r_street_number'] = r_street_number

            #TODO::r_state
            r_state = json_data.get("details",{}).get("listing",{}).get("address",{}).get("state","N/A")
            item['r_state'] = r_state

            #TODO::r_suburb
            r_suburb = json_data.get("details",{}).get("listing",{}).get("address",{}).get("suburb","N/A")
            item['r_suburb'] = r_suburb

            #TODO:: r_agency_name
            try:
                r_agency_name_check = json_data.get("components",{}).get("details",{}).get("components",{}).get("MediaOverviewComponent",{}).get("component",{}).get("mediaOverviewGroups",[])[3].get("items",[])[0].get("agencyName","N/A")
            except:r_agency_name_check = "N/A"
            item['r_agency_name'] = r_agency_name_check

            #TODO:: r_agent_primary_name
            try:
                r_agent_primary_name = json_data.get("components",{}).get("details",{}).get("components",{}).get("MediaOverviewComponent",{}).get("component",{}).get("mediaOverviewGroups",[])[3].get("items",[])[0].get("agentAvatars",[])[0].get("name","N/A")
            except:r_agent_primary_name = "N/A"
            item['r_agent_primary_name'] = r_agent_primary_name

            #TODO:: r_inspection_first_date
            try:
                r_inspection_first_date= json_data.get("details").get("listing").get("inspectionTimes").get("groupedByDay")[0].get("day").get("display").get("longDate")
            except:r_inspection_first_date = "N/A"
            item['r_inspection_first_date'] = r_inspection_first_date

            #TODO:: r_inspection_first_time
            try:
                r_inspection_first_time = json_data.get("details").get("listing").get("inspectionTimes").get("groupedByDay")[0].get("times")[0].get("display").get("time")
            except:r_inspection_first_time = "N/A"
            item['r_inspection_first_time'] = r_inspection_first_time

            #TODO:: r_auction_date
            item['r_auction_date'] = "N/A"

            #TODO:: r_auction_time
            item['r_auction_time'] = "N/A"

            #TODO::r_agency_profile_url
            try:
                r_agency_profile_url = json_data.get("components",{}).get("details",{}).get("components",{}).get("MediaOverviewComponent",{}).get("component",{}).get("mediaOverviewGroups",[])[3].get("items",[])[0].get("profileUrl")
            except:r_agency_profile_url = "N/A"
            item['r_agency_profile_url'] = r_agency_profile_url

            #TODO::r_agent_primary_id
            try:
                r_agent_primary_id = json_data.get("components",{}).get("details",{}).get("components",{}).get("MediaOverviewComponent",{}).get("component",{}).get("mediaOverviewGroups",[])[3].get("items",[])[0].get("agentProfileId")
            except:r_agent_primary_id = "N/A"
            item['r_agent_primary_id'] = r_agent_primary_id

            #TODO::r_postcode
            try:
                r_postcode = json_data.get("components",{}).get("details",{}).get("components",{}).get("InspectionsComponent",{}).get("component",{}).get("content",{}).get("address",{}).get("postcode","N/A")
            except:r_postcode = "N/A"
            item['r_postcode'] = r_postcode

            #TODO::r_latitude
            try:
                r_latitude = json_data.get("details",{}).get("listing",{}).get("address",{}).get("display",{}).get("geocode",{}).get("latitude","N/A")
            except:r_latitude = "N/A"
            item['r_latitude'] = r_latitude

            #TODO::r_longitude
            try:
                r_longitude = json_data.get("details",{}).get("listing",{}).get("address",{}).get("display",{}).get("geocode",{}).get("longitude","N/A")
            except:r_longitude = "N/A"
            item['r_longitude'] = r_longitude

            #TODO::r_floor_plan
            r_floor_plan = "N/A"
            item['r_floor_plan'] = r_floor_plan

            #TODO::r_agent_primary_mobile_number
            try:
                r_agent_primary_mobile_number = json_data.get("details",{}).get("listing",{}).get("listers",[])[0].get("phoneNumber",{}).get("display","N/A")
            except:r_agent_primary_mobile_number = "N/A"
            item['r_agent_primary_mobile_number'] = r_agent_primary_mobile_number

            #TODO::r_agency_id
            r_agency_id = json_data.get("details",{}).get("listing",{}).get("listingCompany",{}).get("id","N/A")
            item['r_agency_id'] = r_agency_id

            #TODO::r_area
            r_area = "N/A"
            item['r_area'] = r_area

            #TODO::r_region
            r_region = "N/A"
            item['r_region'] = r_region

            #TODO::r_headline
            try:
                r_headline_list = []
                r_headline_checking = json_data.get("components").get("details").get("components").get("PropertyHighlightsComponent").get("component").get("propertyHighlights")
                for sub_r_headline in r_headline_checking:
                    get_headline = sub_r_headline.get("headline")
                    r_headline_list.append(get_headline)
            except:r_headline_list = []
            item['r_headline'] = "#||#".join(r_headline_list) if r_headline_list else "N/A"

            #TODO::r_summary_description
            try:
                r_summary_description = json_data.get("components").get("details").get("components").get("PropertyDescriptionComponent").get("component").get("summary")
            except:r_summary_description = "N/A"
            item['r_summary_description'] = r_summary_description

            #TODO::r_is_sold_price
            r_is_sold_price = "N/A"
            item['r_is_sold_price'] = r_is_sold_price

            #TODO::r_is_sold_date
            r_is_sold_date = "N/A"
            item['r_is_sold_date'] = r_is_sold_date

            #TODO::r_is_rural
            r_is_rural = "N/A"
            item['r_is_rural'] = r_is_rural

            #TODO::r_agent_primary_email
            r_agent_primary_email = "N/A"
            item['r_agent_primary_email'] = r_agent_primary_email

            #TODO::r_inspection_second_date
            r_inspection_second_date = "N/A"
            item['r_inspection_second_date'] = r_inspection_second_date

            #TODO::r_inspection_second_time
            r_inspection_second_time = "N/A"
            item['r_inspection_second_time'] = r_inspection_second_time

            #TODO::r_inspection_third_date
            r_inspection_third_date = "N/A"
            item['r_inspection_third_date'] = r_inspection_third_date

            #TODO::r_inspection_third_time
            r_inspection_third_time = "N/A"
            item['r_inspection_third_time'] = r_inspection_third_time

            #TODO::r_inspection_fourth_date
            r_inspection_fourth_date = "N/A"
            item['r_inspection_fourth_date'] = r_inspection_fourth_date

            #TODO::r_inspection_fourth_time
            r_inspection_fourth_time = "N/A"
            item['r_inspection_fourth_time'] = r_inspection_fourth_time

            #TODO::r_inspection_x_date
            r_inspection_x_date = "N/A"
            item['r_inspection_x_date'] = r_inspection_x_date

            #TODO::r_inspection_x_time
            r_inspection_x_time = "N/A"
            item['r_inspection_x_time'] = r_inspection_x_time

            #TODO::r_agent_primary_images
            try:
                r_agent_primary_images = json_data.get("components",{}).get("details",{}).get("components",{}).get("MediaOverviewComponent",{}).get("component",{}).get("mediaOverviewGroups",[])[3].get("items",[])[0].get("agentAvatars",[])[0].get("templatedUrl")
            except:r_agent_primary_images = "N/A"
            item['r_agent_primary_images'] = r_agent_primary_images

            #TODO::r_agency_brand_image_icon
            try:
                r_agency_brand_image_icon = json_data.get("components",{}).get("details",{}).get("components",{}).get("MediaOverviewComponent",{}).get("component",{}).get("mediaOverviewGroups",[])[3].get("items",[])[1].get("templatedLogoUrl")
            except:r_agency_brand_image_icon = "N/A"
            item['r_agency_brand_image_icon'] = r_agency_brand_image_icon

            #TODO::r_listing_images
            try:
                r_listing_images_list = []
                r_listing_images_check = json_data.get("details").get("listing").get("media").get("images")
                for sub_r_listing_images in r_listing_images_check:
                    get_img = sub_r_listing_images.get("templatedUrl")
                    r_listing_images_list.append(get_img.replace("{size}","360x270"))
            except:r_listing_images_list = []
            item['r_listing_images'] = r_listing_images_list if r_listing_images_list else "N/A"

            #TODO::r_listing_date
            r_listing_date = "N/A"
            item['r_listing_date'] = r_listing_date

            #TODO::r_last_updated_date
            try:
                r_last_updated_date = json_data.get("details").get("listingMetrics").get("pageViews").get("lastUpdated").get("value")
            except:r_last_updated_date = "N/A"
            item['r_last_updated_date'] = r_last_updated_date

            #TODO::r_project_id
            r_project_id = "N/A"
            item['r_project_id'] = r_project_id

            #TODO::r_is_new
            r_is_new = "N/A"
            item['r_is_new'] = r_is_new

            #TODO::r_agent_secondary_id
            try:
                r_agent_secondary_id = json_data.get("details",{}).get("listing",{}).get("listers",[])[1].get("id","N/A")
            except:r_agent_secondary_id = "N/A"
            item['r_agent_secondary_id'] = r_agent_secondary_id

            #TODO::r_agent_secondary_name
            try:
                r_agent_secondary_name = json_data.get("details",{}).get("listing",{}).get("listers",[])[1].get("name","N/A")
            except:r_agent_secondary_name = "N/A"
            item['r_agent_secondary_name'] = r_agent_secondary_name

            #TODO::r_agent_secondary_images
            try:
                r_agent_secondary_images = json_data.get("details",{}).get("listing",{}).get("listers",[])[1].get("photo",{}).get("templatedUrl","N/A")
            except:r_agent_secondary_images = "N/A"
            item['r_agent_secondary_images'] = r_agent_secondary_images

            #TODO::r_agent_secondary_mobile_number
            try:
                r_agent_secondary_mobile_number = json_data.get("details",{}).get("listing",{}).get("listers",[])[1].get("phoneNumber",{}).get("display","N/A")
            except:r_agent_secondary_mobile_number = "N/A"
            item['r_agent_secondary_mobile_number'] = r_agent_secondary_mobile_number

            #TODO::r_agent_secondary_email
            r_agent_secondary_email = "N/A"
            item['r_agent_secondary_email'] = r_agent_secondary_email

            #TODO::r_agent_tertiary_id
            r_agent_tertiary_id = "N/A"
            item['r_agent_tertiary_id'] = r_agent_tertiary_id

            #TODO::r_agent_tertiary_name
            r_agent_tertiary_name = "N/A"
            item['r_agent_tertiary_name'] = r_agent_tertiary_name

            #TODO::r_agent_tertiary_images
            r_agent_tertiary_images = "N/A"
            item['r_agent_tertiary_images'] = r_agent_tertiary_images

            #TODO::r_agent_tertiary_mobile_number
            r_agent_tertiary_mobile_number = "N/A"
            item['r_agent_tertiary_mobile_number'] = r_agent_tertiary_mobile_number

            #TODO::r_agent_tertiary_email
            r_agent_tertiary_email = "N/A"
            item['r_agent_tertiary_email'] = r_agent_tertiary_email



            # TODO:: School resource request

            from curl_cffi import requests

            params = {
                'lat': r_latitude,
                'lon': r_longitude,
                'count': '5',
            }
            School_response = requests.get('https://school-service.realestate.com.au/closest_by_type',
                                           params=params,
                                           headers=headers,
                                           impersonate="chrome120",
                                           )

            school_json = School_response.json()

            #TODO::r_nearby_area_landmark_school
            try:
                r_nearby_area_landmark_school =  school_json.get("all")[0].get("address").get("street")
            except:r_nearby_area_landmark_school = "N/A"
            item['r_nearby_area_landmark_school'] = r_nearby_area_landmark_school

            #TODO::r_nals_school_one_name
            try:
                r_nals_school_one_name = school_json.get("all")[0].get("name")
            except:r_nals_school_one_name = "N/A"
            item['r_nals_school_one_name'] = r_nals_school_one_name
            #TODO::r_nals_school_one_type
            try:
                r_nals_school_one_type = school_json.get("all")[0].get("school_type")
            except:r_nals_school_one_type = "N/A"
            item['r_nals_school_one_type'] = r_nals_school_one_type
            #TODO::r_nals_school_one_sector
            try:
                r_nals_school_one_sector = school_json.get("all")[0].get("sector")
            except:r_nals_school_one_sector = "N/A"
            item['r_nals_school_one_sector'] = r_nals_school_one_sector
            #TODO::r_nals_school_one_distance
            try:
                r_nals_school_one_distance = school_json.get("all")[0].get("distance").get("value")
            except:r_nals_school_one_distance = "N/A"
            item['r_nals_school_one_distance'] = r_nals_school_one_distance

            #TODO::r_nals_school_two_name
            try:
                r_nals_school_two_name = school_json.get("all")[1].get("name")
            except:r_nals_school_two_name = "N/A"
            item['r_nals_school_two_name'] = r_nals_school_two_name
            #TODO::r_nals_school_two_type
            try:
                r_nals_school_two_type = school_json.get("all")[1].get("school_type")
            except:r_nals_school_two_type = "N/A"
            item['r_nals_school_two_type'] = r_nals_school_two_type
            #TODO::r_nals_school_two_sector
            try:
                r_nals_school_two_sector = school_json.get("all")[1].get("sector")
            except:r_nals_school_two_sector = "N/A"
            item['r_nals_school_two_sector'] = r_nals_school_two_sector
            #TODO::r_nals_school_two_distance
            try:
                r_nals_school_two_distance = school_json.get("all")[1].get("distance").get("value")
            except:r_nals_school_two_distance = "N/A"
            item['r_nals_school_two_distance'] = r_nals_school_two_distance

            #TODO::r_nals_school_three_name
            try:
                r_nals_school_three_name = school_json.get("all")[2].get("name")
            except:r_nals_school_three_name = "N/A"
            item['r_nals_school_three_name'] = r_nals_school_three_name
            #TODO::r_nals_school_three_type
            try:
                r_nals_school_three_type = school_json.get("all")[2].get("school_type")
            except:r_nals_school_three_type = "N/A"
            item['r_nals_school_three_type'] = r_nals_school_three_type
            #TODO::r_nals_school_three_sector
            try:
                r_nals_school_three_sector = school_json.get("all")[2].get("sector")
            except:r_nals_school_three_sector = "N/A"
            item['r_nals_school_three_sector'] = r_nals_school_three_sector
            #TODO::r_nals_school_three_distance
            try:
                r_nals_school_three_distance = school_json.get("all")[2].get("distance").get("value")
            except:r_nals_school_three_distance = "N/A"
            item['r_nals_school_three_distance'] = r_nals_school_three_distance

            #TODO::r_nals_school_four_name
            try:
                r_nals_school_four_name = school_json.get("all")[3].get("name")
            except:r_nals_school_four_name = "N/A"
            item['r_nals_school_four_name'] = r_nals_school_four_name
            #TODO::r_nals_school_four_type
            try:
                r_nals_school_four_type = school_json.get("all")[3].get("school_type")
            except:r_nals_school_four_type = "N/A"
            item['r_nals_school_four_type'] = r_nals_school_four_type
            #TODO::r_nals_school_four_sector
            try:
                r_nals_school_four_sector = school_json.get("all")[3].get("sector")
            except:r_nals_school_four_sector = "N/A"
            item['r_nals_school_four_sector'] = r_nals_school_four_sector
            #TODO::r_nals_school_four_distance
            try:
                r_nals_school_four_distance = school_json.get("all")[3].get("distance").get("value")
            except:r_nals_school_four_distance = "N/A"
            item['r_nals_school_four_distance'] = r_nals_school_four_distance

            #TODO::r_nals_school_five_name
            try:
                r_nals_school_five_name = school_json.get("all")[4].get("name")
            except:r_nals_school_five_name = "N/A"
            item['r_nals_school_five_name'] = r_nals_school_five_name
            #TODO::r_nals_school_five_type
            try:
                r_nals_school_five_type = school_json.get("all")[4].get("school_type")
            except:r_nals_school_five_type = "N/A"
            item['r_nals_school_five_type'] = r_nals_school_five_type
            #TODO::r_nals_school_five_sector
            try:
                r_nals_school_five_sector = school_json.get("all")[4].get("sector")
            except:r_nals_school_five_sector = "N/A"
            item['r_nals_school_five_sector'] = r_nals_school_five_sector
            #TODO::r_nals_school_five_distance
            try:
                r_nals_school_five_distance = school_json.get("all")[4].get("distance").get("value")
            except:r_nals_school_five_distance = "N/A"
            item['r_nals_school_five_distance'] = r_nals_school_five_distance

            final_result.append(item)

        except Exception as e:
            exc_type, exc_value, exc_tb = sys.exc_info()
            tb = traceback.extract_tb(exc_tb)[-1]  # last traceback frame
            print(f"Error in file: {tb.filename}")
            print(f"Error on line: {tb.lineno}")
            print(f"In function: {tb.name}")
        # #TODO:: hashlib
        # try:
        #     unique_string = f"{fetch_Product_ID}-{fetch_Product_URL}"
        #     hashed_id = hashlib.sha256(unique_string.encode()).hexdigest()
        #     item['_id'] = hashed_id
        #
        #     # Create a new MongoDB client for this thread
        #     client = pymongo.MongoClient(MONGO_URI)
        #     db = client[DB_NAME]
        #     collection_op = db[COLLECTION_OUTPUT]
        #     collection_ip = db[COLLECTION_INPUT]
        # except:print("Something issue in your connection.......")
        #
        # #TODO:: Insert the item
        # try:
        #     collection_op.insert_one(item)
        #     print("Item inserted successfully!")
        # except Exception as e:
        #     print(f"Error: {e}")
        #
        # #TODO::updating portion
        # try:
        #     collection_ip.update_one({"url": fetch_Product_URL}, {"$set": {"status": "Done"}})
        #     print("input status update sucessfully")
        # except Exception as e:
        #     print(e)
        #
        # client.close()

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
    OUTPUT_FILE = f"Realestate_sample1_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    df = pd.DataFrame(final_result)
    df.to_excel(OUTPUT_FILE, index=False)
    print(f"📁 Excel saved: {OUTPUT_FILE}")