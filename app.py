def format_release_tag(branch_name: str, build_number: str) -> str:
    clean_branch = branch_name.replace("/", "-")
    return f"{clean_branch}-build-{build_number}"
# Feature branch test
