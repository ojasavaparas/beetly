import sqlite3, hashlib

conn = sqlite3.connect("bitly.db", check_same_thread=False)
cur = conn.cursor()

DOMAIN = "https://beetly.com/"

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

class Bitly:
    def __init__(self):
        self.short_url = None
        self.long_url = None
        self.user = None

    def createDBTable(self):
        cur.execute(" CREATE TABLE IF NOT EXISTS urls (urlid INTEGER PRIMARY KEY, shortURL varchar,longURL varchar) ")

    def to_base62hash(self, num:int)-> str:
        if num == 0:
            return ALPHABET[0]
        converted = []
        while num > 0:
            num, remainder = divmod(num, 62)
            converted.append(ALPHABET[remainder])
        return "".join(reversed(converted))

    def generateShortUrl(self,  longUrl: str ) -> str:
        bytes = hashlib.sha256(longUrl.encode()).digest()
        num = int.from_bytes(bytes, "big")
        return self.to_base62hash(num)[:6]

    def userPost(self, longUrl) -> str:
        if longUrl is None:
            return ""

        shortUrl = self.generateShortUrl(longUrl)
        self.writetoDB(shortUrl, longUrl)
        return DOMAIN + shortUrl

    def getLongUrl(self, shortUrl):
        code = shortUrl.split("/")[-1]
        cur.execute("SELECT longURL FROM urls WHERE shortURL = ?",(code,))
        validUrl  = cur.fetchone()
        if validUrl is None:
            return None
        return validUrl[0]

    def writetoDB(self, shortURL, longURL):
        self.createDBTable()
        cur.execute("INSERT INTO urls (shortURL, longURL) VALUES (?, ?)", (shortURL, longURL))
        conn.commit()
    
if __name__ == "__main__":
    b = Bitly()
    code = b.userPost("https://example.com")
    print(code)
    print(b.getLongUrl(code))
    conn.close()