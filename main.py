import argparse
from src.pipeline import run_pipeline

def main():
    parser = argparse.ArgumentParser(description="CPU-friendly Photogrammetry MVP")
    parser.add_argument(
        "--base-dir", 
        type=str, 
        default=".", 
        help="Base directory containing the data/images folder (default: current directory)"
    )
    parser.add_argument(
        "--max-width", 
        type=int, 
        default=1200, 
        help="Maximum width to resize images to (default: 1200)"
    )
    
    args = parser.parse_args()
    
    run_pipeline(base_dir=args.base_dir, max_width=args.max_width)

if __name__ == "__main__":
    main()
