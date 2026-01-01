from geopy.geocoders import Nominatim 



def geocode_address(address: str): 
    geolocator = Nominatim(user_agent="easylab_app") 
    location = geolocator.geocode(address) 
    if not location: 
        return None, None 
    return location.latitude, location.longitude