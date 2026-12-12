from functions.get_files_info import get_files_info

print(get_files_info("calculator", "."))        # Success
print(get_files_info("calculator", "pkg"))      # Success
print(get_files_info("calculator", "/bin"))     # Error: outside
print(get_files_info("calculator", "../"))      # Error: outside
