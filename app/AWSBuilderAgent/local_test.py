from __future__ import annotations

import json
import sys

from .main import handle_request


def main() -> None:
    prompt = " ".join(sys.argv[1:]) or "Build a production-ready multi-agent AI workflow on AWS"
    result = handle_request({"prompt": prompt})
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

