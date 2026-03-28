import json

# Save post to JSON file
def save_post(post):
    with open("posts.json", "r+") as f:
        data = json.load(f)
        data.append(post)
        f.seek(0)
        json.dump(data, f, indent=4)

# Check duplicate post
def is_duplicate(post):
    with open("posts.json", "r") as f:
        data = json.load(f)
        return post in data
