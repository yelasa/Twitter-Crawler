import tweepy
import csv
import time
# https://docs.tweepy.org/en/stable/client.html
# https://docs.tweepy.org/en/stable/client.html#search-tweets


class TwitterClient: 
# self belongs to the current object
    def __init__(self, bearer_token):
       # interacts with twitter API
       authentication = tweepy.Client(bearer_token, wait_on_rate_limit=True) 
       self.twitter_attribute = authentication # interacts with twitter API
      
# Return the tweets stored in the attribute 
    def search_recent_tweets(self, query):
        tweets = self.twitter_attribute.search_recent_tweets(
            query=query,
            max_results=100,
        # twitter.authentication.search_recent_tweets
        ) 
        return tweets

def twitter_input():
    query = input("Type a keyword you would like to search for: ")
    return query # returns user's input to where the function is called

# Get the authentication code 
def get_bearer_token():
    return "AAAAAAAAAAAAAAAAAAAAABjh6AEAAAAAe7dSF5ZT8INgv9iOOYoZhoHuEaw%3D1EV3VPCSxbyxMHPt8a1lwwQOkKVZCPV5fXfFBIEC2ijYkkPMz9"

def main():
    bearer_token = get_bearer_token()
    twitter = TwitterClient(bearer_token)

    query = twitter_input()
    # Returns the users choice of keyword 
    response = twitter.search_recent_tweets(query)
    print(response)



  # Open the tweets on each seperate line with spaces
    with open('tweets.csv', 'w', newline='', encoding='utf-8') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(response)


  # open in a cvs file, convert the users input into strings 
  
if __name__ == "__main__":
    main()


            
  