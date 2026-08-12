import hashlib, psycopg

DOMAIN = "https://beetly.com/"

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

class Bitly:

    def createDBTable(self):
        with psycopg.connect("dbname=beetly") as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS urls ( urlid    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, shorturl TEXT UNIQUE, longurl  TEXT NOT NULL)")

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
        with psycopg.connect("dbname=beetly") as conn:
            validUrl = conn.execute("SELECT longURL FROM urls WHERE shortURL = %s",(code,)).fetchone()
        if validUrl is None:
            return None
        return validUrl[0]

    def writetoDB(self, shortURL, longURL):
        self.createDBTable()
        with psycopg.connect("dbname=beetly") as conn:
            result = conn.execute(
                "INSERT INTO urls (shortURL, longURL) VALUES (%s, %s) ON CONFLICT (shorturl) DO NOTHING",
                (shortURL, longURL),
            )
        if result.rowcount == 0:
          existing = self.getLongUrl(shortURL)
          if existing != longURL:
              raise Exception(f"collision on {shortURL}: maps to {existing!r}, refused {longURL!r}")
    
if __name__ == "__main__":
    b = Bitly()
    code = b.userPost("https://example.com")
    print(code)
    print(b.getLongUrl(code))