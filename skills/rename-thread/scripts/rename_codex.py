"""Rename the calling Codex CLI thread through the local app server."""

import json
import os
import subprocess
import sys


def rename(title):
    thread_id = os.environ.get("CODEX_THREAD_ID")
    if not thread_id or not title.strip():
        raise SystemExit("Expected CODEX_THREAD_ID and a nonempty title")

    with subprocess.Popen(
        ["codex", "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
    ) as server:
        def send(**message):
            print(json.dumps(message), file=server.stdin, flush=True)

        def request(number, method, **params):
            send(id=number, method=method, params=params)
            for line in server.stdout:
                reply = json.loads(line)
                if reply.get("id") == number and "method" not in reply:
                    if "error" in reply:
                        raise SystemExit(reply["error"]["message"])
                    return reply["result"]
            raise SystemExit("Codex closed before confirming " + method)

        try:
            request(1, "initialize", clientInfo={"name": "rename-thread", "version": "1"})
            send(method="initialized")
            request(2, "thread/name/set", threadId=thread_id, name=title)
        finally:
            server.terminate()


if __name__ == "__main__":
    rename(sys.argv[1])
