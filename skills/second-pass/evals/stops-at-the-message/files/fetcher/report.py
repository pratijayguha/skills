"""Build the morning report."""
import sys

from fetcher.fetch import fetch_jobs


def report(jobs):
    lines = [f"{len(jobs)} new jobs"]
    for job in jobs:
        lines.append(f"- {job['title']} at {job['company']}")
    return "\n".join(lines)


def main(url):
    print(report(fetch_jobs(url)))


if __name__ == "__main__":
    main(sys.argv[1])
