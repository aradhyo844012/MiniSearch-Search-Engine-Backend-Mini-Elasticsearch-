import urllib.request
import urllib.error
import os


SUPABASE_URL = os.environ.get(
    "SUPABASE_URL", ""
).rstrip("/")

SUPABASE_SECRET_KEY = os.environ.get(
    "SUPABASE_SECRET_KEY", ""
)


def is_supabase_configured():
    return bool(
        SUPABASE_URL and SUPABASE_SECRET_KEY
    )



def get_supabase_headers():
    return {
        "apikey": SUPABASE_SECRET_KEY,
        "Content-Type": "application/json"
    }

def test_supabase_connection():
    if not is_supabase_configured():
        return False, "Supabase environment variables are missing"

    url = (
        f"{SUPABASE_URL}/rest/v1/collections"
        "?select=id&limit=1"
    )

    request = urllib.request.Request(
        url,
        headers=get_supabase_headers(),
        method="GET"
    )

    try:
        with urllib.request.urlopen(
            request, timeout=10
        ) as response:
            return True, f"Connected: HTTP {response.status}"

    except urllib.error.HTTPError as error:
        return False, f"Supabase returned HTTP {error.code}"

    except urllib.error.URLError:
        return False, "Could not reach Supabase"