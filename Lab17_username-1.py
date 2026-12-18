"""
Program Name: Lab 17 - Hacker News API
Author: Misker Negash
Purpose: Retrieve popular Hacker News articles and
handle missing comment counts.
Starter Code: Python Crash Course, Chapter 17,
hn_submissions.py, page 391.
Date: December 18, 2026
"""
import plotly.express as px
import requests
from operator import itemgetter

# Make an API call and store the response.
url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
r = requests.get(url)
print("Status code:", r.status_code)

# Process information about each submission.
submission_ids = r.json()
submission_dicts = []

for submission_id in submission_ids[:30]:
    url = ('https://hacker-news.firebaseio.com/v0/item/' +
           str(submission_id) + '.json')
    submission_r = requests.get(url)
    print(submission_r.status_code)
    response_dict = submission_r.json()
    # Skip unavailable submissions.
    if not response_dict:
      continue

    submission_dict = {
        'title': response_dict.get('title', 'Untitled'),
        'link': 'http://news.ycombinator.com/item?id=' + str(submission_id),
        'comments': response_dict.get('descendants', 0)
    }

    submission_dicts.append(submission_dict)

submission_dicts = sorted(submission_dicts,
                          key=itemgetter('comments'),
                          reverse=True)

for submission_dict in submission_dicts:
    print("\nTitle:", submission_dict['title'])
    print("Discussion link:", submission_dict['link'])
    print("Comments:", submission_dict['comments'])
# Prepare data for visualization.
titles = []
comments = []

for submission in submission_dicts:
    title = submission['title']
    link = submission['link']
    titles.append(f'<a href="{link}">{title}</a>')
    comments.append(submission['comments'])

# Create an interactive bar chart.
fig = px.bar(
    x=titles,
    y=comments,
    title='Most Popular Hacker News Articles',
    labels={'x': 'Articles', 'y': 'Number of Comments'}
)

fig.show()