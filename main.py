from curl_cffi import requests

cookies = {
    'Country': 'IN',
    'ew_bkt': '44',
    'reauid': 'aff437178b2d01000101ed682e03000021270b00',
    'KFC': 'htcC5Khdn0foo1YwahfoOXiYTkKKeebjvGQ0P1qf4b4=|1760362756378',
    'split_audience': 'e',
    'AMCVS_341225BE55BBF7E17F000101%40AdobeOrg': '1',
    's_nr30': '1760362758025-New',
    '_sp_ses.2fe7': '*',
    '_sp_id.2fe7': '770fad12-d5cf-416d-9881-f27c3d6fe332.1760362758.1.1760362758.1760362758.20789926-2e68-4477-ab2d-6726853a5218',
    's_ecid': 'MCMID%7C22562077053371329110448516161311053173',
    'AMCV_341225BE55BBF7E17F000101%40AdobeOrg': '179643557%7CMCIDTS%7C20375%7CMCMID%7C22562077053371329110448516161311053173%7CMCAAMLH-1760967557%7C12%7CMCAAMB-1760967557%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1760369958s%7CNONE%7CMCAID%7CNONE%7CvVersion%7C5.5.0',
    's_cc': 'true',
    '_gcl_au': '1.1.1126084451.1760362758',
    '_fbp': 'fb.2.1760362758600.856655754971018034',
    'VT_LANG': 'language%3Den-US',
    'mid': '8018802084264017491',
    '_ga_3J0XCBB972': 'GS2.1.s1760362759$o1$g0$t1760362759$j60$l0$h0',
    '_ga': 'GA1.1.2124030813.1760362759',
    'utag_main': 'v_id:0199ddcbfb420011cf40e92a46d70506f0048067007e8$_sn:1$_se:1$_ss:1$_st:1760364556936$ses_id:1760362756936%3Bexp-session$_pn:1%3Bexp-session$vapi_domain:realestate.com.au$dc_visit:1$dc_event:1%3Bexp-session$_prevpage:rea%3Abuy%3Aproperty%20details%3Bexp-1760366358021$dc_region:ap-southeast-2%3Bexp-session$adform_uid:554711832568391610%3Bexp-session',
    'topid': 'REAUID:AFF437178B2D01000101ED682E03000021270B00',
    'DM_SitId1464': '1',
    'DM_SitId1464SecId12708': '1',
    'myid5_id': 'ID5*8quN-p4US_4nzVnq21IpssBffdeuYZOi0hUqWOlBk9j__2jtAQdaAAEBCmhmcGYAVcaxfkhAlWSQL-HvvGvDQw',
    'nol_fpid': 'jwo1j55w3ci0mdkd3wgmz3u7xolnk1760362760|1760362760073|1760362760073|1760362760073',
    'KP_UIDz-ssn': '0f68bnkMU3euwlYxtTHdLwCcgBKKXHmNlohTOH5P0lGrLyISthlBxOnNloobwtzF3N5KzId9o4gxB3zUwrDpz6rdrOvPmfCBhkTFZ2jBd3JxM1MKVYTAaGHqozZkIIr9YtsqwgriLse0scdRV7viu5gFcUsoal4DcoJHlfF8061Lncq',
    'KP_UIDz': '0f68bnkMU3euwlYxtTHdLwCcgBKKXHmNlohTOH5P0lGrLyISthlBxOnNloobwtzF3N5KzId9o4gxB3zUwrDpz6rdrOvPmfCBhkTFZ2jBd3JxM1MKVYTAaGHqozZkIIr9YtsqwgriLse0scdRV7viu5gFcUsoal4DcoJHlfF8061Lncq',
    'QSI_HistorySession': 'https%3A%2F%2Fwww.realestate.com.au%2Fproperty-apartment-nsw-mays%2Bhill-147127840~1760362771915',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://www.realestate.com.au/property-apartment-nsw-mays+hill-147127840',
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

response = requests.get(
    'https://www.realestate.com.au/property-apartment-nsw-mays+hill-147127840',
    # cookies=cookies,
    headers=headers,
    impersonate="chrome120",
    proxies=proxy,
    verify=False
)

with open("demo_html.html","w",encoding="utf-8") as e:
    e.write(response.text)