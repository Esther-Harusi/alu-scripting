#!/usr/bin/python3
"""Print the titles of the first 10 Hot Posts"""
import requests


def top_ten(subreddit):
    """The top ten titles"""
    headers = {'User-Agent': 'MyAPI/0.0.1'}
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    response = requests.get(
        url, headers=headers, allow_redirects=False)

    if response.status_code == 200:
        json_data = response.json()
        children = json_data.get('data').get('children')
        for i in range(10):
            print(children[i].get('data').get('title'))
    else:
        print(None)
