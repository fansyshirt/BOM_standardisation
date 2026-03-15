import httpx
import urllib.parse

BASE_AUTH = "https://auth.altium.com"
BASE_WORKSPACE = "https://queensland-university-of-technology-15.365.altium.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "*/*"
}


def login():
    """
    Performs the authentication steps to log into an Altium account and gets the session cookies

    :return: http.cookiejar.CookieJar of session cookies, or None if authentication failed
    """
    print("Please log in")
    USERNAME = input("Username:\n>> ")
    PASSWORD = input("Password:\n>> ")

    with httpx.Client(http2=True, headers=HEADERS, follow_redirects=False) as client:

        print("Obtaining OAuth parameters")

        r = client.get(f"{BASE_WORKSPACE}/designs")
        redirect = r.headers.get("Location")

        #print("Redirect:", redirect)
        #parsed = urllib.parse.urlparse(redirect)
        #oauth_params = urllib.parse.parse_qs(parsed.query)
        #print("\nExtracted OAuth parameters:")
        #print("client_id:", client_id)

        print("Requesting /connect/authorize")

        r = client.get(redirect)
        signin_url = r.headers.get("Location")
        #print("Signin URL:", signin_url)
        parsed = urllib.parse.urlparse(signin_url)
        return_url = urllib.parse.parse_qs(parsed.query)["ReturnUrl"][0]

        print("Getting authentication methods")

        r = client.post(
            f"{BASE_AUTH}/api/userContext/authenticationMethods",
            headers={"Content-Type": "application/json-patch+json"},
            json={
                "userName": USERNAME,
                "returnUrl": return_url,
                "includeMethods": None
            }
        )
        name = r.json()['user']['fullName']
        #print(name)
        #print("Auth methods:", r.json())

        print("Signing in")

        r = client.post(
            f"{BASE_AUTH}/api/account/signIn",
            headers={"Content-Type": "application/json-patch+json"},
            json={
                "userName": USERNAME,
                "password": PASSWORD,
                "persistent": True,
                "returnUrl": return_url
            }
        )

        if r.json().get("error"):
            print(r.json().get("error"))
            print(r.json().get("message"))
            return None
        callback = r.json()["returnUrl"]

        print("Getting callback")

        r = client.get(f"{BASE_AUTH}{callback}")
        oauth_redirect = r.headers.get("Location")
        #print("OAuth redirect:", oauth_redirect)

        print("Calling workspace oauthcallback")
        r = client.get(oauth_redirect, follow_redirects=True)
        #print("Final URL:", r.url)
        #print("\nCookies stored:")

        print(f"Signed in as {name}")

        return client.cookies.jar


if __name__ == "__main__":
    cookies = login()
    print(list(cookies))
