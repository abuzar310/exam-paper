"""Runs upload.py with a short-lived OAuth access token instead of the saved sign-in.

    YT_TOKEN=ya29... python3 tools/youtube/upload_token.py --only english-lessons --privacy public [--video-dir DIR]

The token comes from the OAuth Playground (scope youtube.upload + youtube) and lasts about an hour. It is read from
the environment only and never written anywhere. Uses youtube.googleapis.com, the same API under another host name.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import upload as U

U.API = "https://youtube.googleapis.com"
U.auth_header = lambda force=False: {"Authorization": "Bearer " + os.environ["YT_TOKEN"]}
sys.argv = ["upload.py"] + sys.argv[1:]
U.main()
