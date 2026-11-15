import requests


headers = {
    "AIC-User-Agent": "museum-crawler (mmeng3@berklee.edu)",
    "User-Agent": "museum-crawler (mmeng3@berklee.edu)",
} 

params = { 
	'q' : 'cats', 
	'fields' : "title,artist_display,date_display" # no spaces here
}

# retrieve user input for title and year range.
response = requests.get("https://api.artic.edu/api/v1/artworks", params=params, headers=headers)

def format_and_print(data, min, max): # data param should be a dict
  art_data = data['data']

  for d in art_data:
		# get values here
        title = d['title']
        artist = d['artist_display']
        year = d['date_display']

        # Check if the year is within the range
        if year.isdigit():
            if min <= int(year) <= max:
                print(f"{title} is by {artist} which was displayed on {year}")

search = input("What would you like to search? ")
min_year = int(input("What's the minimum year you'd like to search? "))
max_year = int(input("What's the maximum year you'd like to search? "))

data = response.json()
format_and_print(data, min_year, max_year) # REMEMBER, THIS IS FUNCTION CALL
