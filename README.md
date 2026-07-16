# Instagram Follower Check

This script compares two Instagram data exports and prints the accounts you follow that do not follow you back.

## Files

- `Follower.py`: the script
- `following.json`: Instagram export containing the accounts you follow
- `followers_1.json`: Instagram export containing the accounts that follow you

## Expected Data Shape

`Follower.py` expects the following structure:

### `following.json`

Top-level object with a `relationships_following` array.
Each item should contain:

- `title`: the username being followed

Example:

```json
{
  "relationships_following": [
    {
      "title": "example_user",
      "string_list_data": [
        {
          "href": "https://www.instagram.com/_u/example_user",
          "timestamp": 1234567890
        }
      ]
    }
  ]
}
```

### `followers_1.json`

Top-level array of objects.
Each item should contain:

- `string_list_data[0].value`: the follower's username

Example:

```json
[
  {
    "title": "",
    "media_list_data": [],
    "string_list_data": [
      {
        "href": "https://www.instagram.com/example_follower",
        "value": "example_follower",
        "timestamp": 1234567890
      }
    ]
  }
]
```

## Usage

Place the export files in the same directory as `Follower.py`, then run:

```bash
python Follower.py
```
