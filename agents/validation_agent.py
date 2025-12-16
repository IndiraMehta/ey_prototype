# import requests
# import numpy as np
# from utils.address_utils import normalize_address
# from utils.fuzzy_utils import fuzzy_match
# from utils.web_utils import scrape_practice_website

# class ValidationAgent:
#     def query_npi(self, npi=None, first=None, last=None):
#         url = "https://npiregistry.cms.hhs.gov/api/"
#         params = {"version": "2.1"}

#         if npi:
#             params["number"] = str(npi)
#         else:
#             params.update({"first_name": first, "last_name": last})

#         resp = requests.get(url, params=params, timeout=10)
#         data = resp.json()
#         return (data.get("results") or [None])[0]

#     def validate(self, row):
#         name = row.get("Hospital_Name", "")
#         # address = row["Address"]
#         address = row.get("Address_Original_First_Line", "")
#         npi = str(row.get("NPI", "")).strip()
#         website = row.get("Website", "")

#         npi_data = self.query_npi(npi=npi) if npi.isdigit() else None

#         registry_name = npi_data["basic"]["name"] if npi_data else ""
#         registry_addr = npi_data["addresses"][0]["address_1"] if npi_data else ""

#         name_score = fuzzy_match(name, registry_name)["composite"]
#         addr_score = fuzzy_match(
#             normalize_address(address),
#             normalize_address(registry_addr)
#         )["composite"]

#         web = scrape_practice_website(website)

#         return {
#             "name_score": name_score,
#             "address_score": addr_score,
#             "overall_score": np.mean([name_score, addr_score]),
#             "website_phone": web["found_phone"],
#             "website_address": web["found_address"]
#         }

from utils.web_utils import scrape_practice_website

class ValidationAgent:
    # def validate(self, row):
    #     name = row.get("Hospital_Name", "")
    #     address = row.get("Address_Original_First_Line", "")
    #     phone = row.get("Telephone", "") or row.get("Mobile_Number", "")
    #     website = row.get("Website", "")
    #     registration = row.get("Hospital_Regis_Number", "")

    #     confidence = 0
    #     issues = []

    #     if name:
    #         confidence += 25
    #     else:
    #         issues.append("Missing hospital name")

    #     if address:
    #         confidence += 25
    #     else:
    #         issues.append("Missing address")

    #     if phone:
    #         confidence += 20
    #     else:
    #         issues.append("Missing phone number")

    #     if registration:
    #         confidence += 15
    #     else:
    #         issues.append("Missing registration number")

    #     web = scrape_practice_website(website)
    #     if web["reachable"]:
    #         confidence += 15
    #     else:
    #         issues.append("Website not reachable")

    #     return {
    #         "Provider_Name": name,
    #         "Validated_Address": address,
    #         "Validated_Phone": phone,
    #         "Website_Reachable": web["reachable"],
    #         "Overall_Confidence": confidence,
    #         "Validation_Issues": "; ".join(issues) if issues else "None"
    #     }
    def validate(self, row):
        name = row.get("Hospital_Name", "")
        address = row.get("Address_Original_First_Line", "")
        npi = str(row.get("NPI", "")).strip()
        website = row.get("Website", "")
    
        # Defaults (IMPORTANT)
        name_score = 0.0
        addr_score = 0.0
    
        npi_data = None
        if npi.isdigit():
            try:
                npi_data = self.query_npi(npi=npi)
            except Exception:
                npi_data = None
    
        registry_name = ""
        registry_addr = ""
    
        if npi_data:
            registry_name = npi_data.get("basic", {}).get("name", "")
            addresses = npi_data.get("addresses", [])
            if addresses:
                registry_addr = addresses[0].get("address_1", "")
    
        if name and registry_name:
            name_score = fuzzy_match(name, registry_name)["composite"]
    
        if address and registry_addr:
            addr_score = fuzzy_match(
                normalize_address(address),
                normalize_address(registry_addr)
            )["composite"]
    
        # web = scrape_practice_website(website)

        web = {
            "reachable": False,
            "found_phone": False,
            "found_address": False
            }

        if website and website.startswith("http"):
            web = scrape_practice_website(website)

        overall = round((name_score + addr_score) / 2, 2)
    
        return {
            "name_score": name_score,
            "address_score": addr_score,
            "overall_score": overall,
            "website_reachable": web["reachable"],
            "website_phone": web["found_phone"],
            "website_address": web["found_address"]
        }
    