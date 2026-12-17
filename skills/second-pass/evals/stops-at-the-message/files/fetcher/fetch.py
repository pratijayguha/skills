"""Fetch the day's job listings."""
import json
import logging
import urllib.request

log = logging.getLogger(__name__)


def fetch_jobs(url, timeout=30):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return json.load(response)
    except TimeoutError:
        log.warning("fetch timed out after %ss", timeout)
        return []
