class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        output = []
        self.following[userId].add(userId)
        for user in self.following[userId]:
            for tweet in self.tweets[user][-10:]:
                heapq.heappush(output, tweet)
                if len(output) > 10:
                    heapq.heappop(output)
        output.sort(reverse=True)
        return [tweetId for time, tweetId in output]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
