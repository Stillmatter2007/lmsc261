import requests # import library
import json 

client_id = "7f7d373825da4c55ba08a2e0358b67af"#request, sending request to internet and get data
client_secret = "a2bbae0618f64eb997ada26506dade31"

url = 'https://accounts.spotify.com/api/token' # defining url. this url is the API Endpoint Spotify uses to access Token

response = requests.post( # it's post because its like submitting an ID to spotify
    url, # where to send the request
    data={ # Your message, which is a dictionary (What to get)
        'grant_type': 'client_credentials', # type of access
        'client_id': client_id, 
        'client_secret': client_secret
    }
)

print(response.status_code)
if response.status_code == 200:
    data = response.json()
    access_token = data['access_token']
    print('Successfully connected to Spotify!')

# that was for access and connection

# from here, it's for artist info

    artist_name = input('Enter Artist Name: ')

    search_url = 'https://api.spotify.com/v1/search'

    headers = {
        'Authorization': 'Bearer ' + access_token #IDK how this "bearer" thing work, but I was told that this is spotify's required format for access
    }  # Carries the info for access to the website


 # get info
    search_params = {"q": artist_name, "type": "album", "limit": 10}

    search_res = requests.get("https://api.spotify.com/v1/search", headers=headers, params=search_params)
    search_res_dict = search_res.json()
    albums_list = search_res_dict.get('albums').get('items')

    for album in albums_list:
        print(album.get('name'))
        print(album.get('release_date'))
    formatted = json.dumps(search_res_dict, indent=4)
   # print(formatted)

"""
    artist_id = search_res["artists"]["items"][0]["id"]

    #Fetch the artist's albums and singles
    albums_params = {"include_groups": "album,single", "limit": 10}

    albums_res = requests.get(
        f"https://spotify.com{artist_id}/albums",
        headers=headers,
        params=albums_params,
    ).json()

    search_response = requests.get( # this tie GET instead of POST, because we are retrieving data
        search_url,
        headers=headers,
    )

    print(search_response.status_code)
 #   print(search_response.json())
    formatted = json.dumps(search_response.json(), indent= 4)
    print (formatted)

else:
    print('Connection failed.') """