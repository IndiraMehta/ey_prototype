# import usaddress
# from scourgify import normalize_address_record

# def normalize_address(addr):
#     if not addr.strip():
#         return ""
#     try:
#         parsed, _ = usaddress.tag(addr)
#         norm = normalize_address_record(parsed)
#         return " ".join(norm.values())
#     except:
#         return addr
import usaddress

def normalize_address(address):
    """
    Normalize US address using usaddress only
    """
    try:
        parsed, _ = usaddress.tag(address)
        normalized = {
            "street": " ".join([
                parsed.get("AddressNumber", ""),
                parsed.get("StreetName", ""),
                parsed.get("StreetNamePostType", "")
            ]).strip(),
            "city": parsed.get("PlaceName", ""),
            "state": parsed.get("StateName", ""),
            "zip": parsed.get("ZipCode", "")
        }
        return normalized
    except Exception:
        return {
            "street": "",
            "city": "",
            "state": "",
            "zip": ""
        }
