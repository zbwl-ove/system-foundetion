# from pathlib import Path

# def read_file_safely(file_path: str | Path) -> str | None:
#     path = Path(file_path)  # Ensures strings are converted to Path objects
    
#     if not path.is_file():
#         print(f"File not found: {path}")
#         return None
        
#     return path.read_text(encoding="utf-8")

# # Works with both strings and Path objects
# content = read_file_safely("/home/love/SystemFoundation/linux-security-toolkit/sample_logs/auth.log")
# content = read_file_safely(Path("/home/love/SystemFoundation/linux-security-toolkit/sample_logs/auth.log"))
# if content is not None:
#     print ( content )