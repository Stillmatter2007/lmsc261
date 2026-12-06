import requests # import library
import json 
import os
from dotenv import load_dotenv
import customtkinter as tk #ui

load_dotenv('client_info.env')

client_id = os.getenv('Client_ID')
client_secret = os.getenv('Client_Secret')

url = 'https://accounts.spotify.com/api/token' # defining url. this url is the API Endpoint Spotify uses to access Token

response = requests.post( # it's post because its like submitting an ID to spotify
    url, # where to send the request
    data={ # Your message, which is a dictionary (What to get)
        'grant_type': 'client_credentials',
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

    def search_releases(): # This part is now a function, because I need user to click "search" instead of just search automatically.

        artist_names = entry.get()
        textbox.delete('1.0', 'end') # deletng last output, from 1.0 (the very start) to end.
        artist_list = artist_names.split(',')

        search_url = 'https://api.spotify.com/v1/search'

        headers = {
            'Authorization': 'Bearer ' + access_token
        }

        for artist_name in artist_list:

            artist_name = artist_name.strip()  # stripping the input, so that if the user types space before or after it gets removed.

            textbox.insert('end', '\nArtist: ' + artist_name + '\n') # replacing "print".

            # get info
            search_params = {"q": artist_name, "type": "album", "limit": 10}

            search_res = requests.get(search_url, headers=headers, params=search_params)
            search_res_dict = search_res.json()
            albums_list = search_res_dict.get('albums').get('items')

            def get_release_date(album):
                return album.get('release_date')

            sorted_albums = sorted( # for example, if input is 1 9 8 7, sorted the output will be 1 7 8 9.
                albums_list,
                key=get_release_date,
                reverse=True # reversing the order, so that I get newest to oldest
            )

            latest_albums = sorted_albums[:3] # slicing the list, only keeping the latest three.

            for album in latest_albums:

                textbox.insert('end', album.get('name') + '\n') 
                textbox.insert('end', album.get('release_date') + '\n') 
                textbox.insert('end', album.get('album_type') + '\n\n')  # two empty lines, easier to differenciate multiple artst infos.

            formatted = json.dumps(search_res_dict, indent=4)


# ui code

    def clear_results():
        entry.delete(0, 'end') # clear input window
        textbox.delete('1.0', 'end') # clear output window

    tk.set_appearance_mode('dark')

    root = tk.CTk()
    root.title('Release Radar')
    root.geometry('600x500')

    root.columnconfigure(0, weight=1)
    root.columnconfigure(1, weight=1)
    root.rowconfigure(4, weight=1)

    title = tk.CTkLabel(root, text='Release Radar')
    title.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

    label = tk.CTkLabel(root, text='Enter Artist Names (separated by commas):')
    label.grid(row=1, column=0, columnspan=2, padx=10, pady=5)

    entry = tk.CTkEntry(root)
    entry.grid(row=2, column=0, columnspan=2, padx=10, pady=5)

    search_button = tk.CTkButton(root, text='Search', command=search_releases) # so the function triggered here is defiend earlier on line 34.
    search_button.grid(row=3, column=0, padx=10, pady=5)

    clear_button = tk.CTkButton(root, text='Clear', command=clear_results) # this too, defined earlier on line 81
    clear_button.grid(row=3, column=1, padx=10, pady=5)

    textbox = tk.CTkTextbox(root, width=500, height=300)
    textbox.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

    root.mainloop()

# Important note: I designed the ui myself, but when integrating it with the code I had a lot of trouble I couldn't resolve. I asked ai for help on understanding where should I put the ui codes, and what parts should I change or add in the original code for it to work on the ui. I avoided using any direct code from ai and put down notes everywhere while learning. I am aware that if I did this sooner, I could have had help from you on class instead. I was bothered by personal matter over and after the break I couldn't focus on any project, I could barely prepare for the exams. I want you to know that I really didn't mean to have such slow progress. I sincerely apologise. Hope u like the tool! PS. the file .env file containing the user ID and user secret is sent throught email for safety.