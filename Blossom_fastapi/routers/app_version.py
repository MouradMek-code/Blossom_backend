import os

from fastapi import APIRouter

router = APIRouter(prefix="/app", tags=["app"])


def _version_code(name: str) -> int:
    try:
        return max(0, int(os.getenv(name, "0")))
    except ValueError:
        return 0


@router.get("/version")
def app_version():
    """What the app asks when it opens. Below min_version_code it shows
    "Update required" and sends people to Google Play.

    Set MIN_ANDROID_VERSION_CODE on Render only once that version is live on
    Google Play (the review build must never be below it). 0 or unset: no one
    is blocked."""
    return {
        "android": {
            "min_version_code": _version_code("MIN_ANDROID_VERSION_CODE"),
            "latest_version_code": _version_code("LATEST_ANDROID_VERSION_CODE"),
        }
    }
