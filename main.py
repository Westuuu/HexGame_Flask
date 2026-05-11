import argparse
from app import init_app

def parse_args():
    parser = argparse.ArgumentParser(description="Hex Flask API")
    parser.add_argument(
        "--storage",
        choices=["memory", "file"],
        default="file",
        help="Storage backend",
    )
    parser.add_argument(
        "--save-dir",
        default="savedGames",
        dest="saveDir",
        help="Directory for file storage",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8999,
        help="Port to listen on",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    app = init_app(storageType=args.storage, saveDir=args.saveDir)
    print(app.url_map)
    app.run(port=args.port, debug=True)