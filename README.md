# Playwright Command Collector

This script uses Playwright to connect to an already running Chromium/Chrome instance, navigate through a series of pages, read command text from an open browser extension popup, slightly modify each command, and save the results to a `commands.txt` file.

## What the script does

For each numbered page in a sequence:

1. Navigates to a video page using a numbered URL pattern.
2. Finds the already-open extension popup page.
3. Clicks a toggle button in the popup.
4. Waits until the user provides input in the popup's command field.
5. Reads the command value from the popup.
6. Modifies the command text:
   - changes the file extension at the end to `mp4`
   - appends:
     - `-sv best`
     - `-sa best`
7. Stores the modified command in memory.
8. Clears the popup input.
9. After all pages are processed, writes all collected commands to `commands.txt`.

## Requirements

- Python 3.9+
- Playwright for Python
- WideVine Proxy Extension
- A Chromium/Chrome browser running with remote debugging enabled
- A browser context that already contains:
  - the target website page
  - the extension popup page

## Installation

Install Playwright:

```bash
pip install playwright
```

Install Playwright browsers if needed:

```bash
playwright install
```

## Configuration

Edit these variables in the script before running:

```python
EXTENSION_PATH = "C:\\Users\\gabe\\Downloads\\WidevineProxy2-main"
EXTENSION_ID = "lockbjcdgmlfcibelaolppokpokiilel"
url = "EXAMPLE_URL.COM"
```

### Notes

- `url` should be the base URL used to detect the target page and build the numbered page paths.
- The script expects pages in the format:

```text
{url}video-1/
{url}video-2/
```

- The script currently loops through `108` pages:

```python
for i in range(108):
```

Change that number if needed.

## How it works

The script connects to Chrome over CDP:

```python
browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
```

It then searches the first browser context for:

- an extension page whose URL starts with `chrome-extension://`
- a navigation page whose URL starts with the configured `url`

These are assigned to:

- `popup_page`
- `nav_page`

The script then uses those two pages for the rest of the automation.

## Output

The script creates a file named:

```text
commands.txt
```

Each processed command is written on its own line.

## Expected extension elements

The extension popup is expected to contain these selectors:

- `.toggleButton`
- `#command`
- `#clear`

If those selectors change, the script will need to be updated.

## Example command transformation

If the popup returns something like:

```text
some-command-output.m3u8
```

the script transforms it into:

```text
some-command-output.mp4 -sv best -sa best
```

## Limitations

- Assumes the browser is already running and accessible at `http://127.0.0.1:9222`
- Assumes the correct browser context is `browser.contexts[0]`
- Assumes both the extension popup and target site are already open
- Assumes the popup input is manually populated before the script continues
- No error handling is included if:
  - the browser is not available
  - the expected pages are missing
  - selectors are not found
  - navigation fails

## Possible improvements

- Add error handling for missing pages and selectors
- Validate that `popup_page` and `nav_page` were found before use
- Make the number of pages configurable through arguments
- Add logging instead of `print()`
- Save progress incrementally in case the script stops early
- Remove unused variables such as:
  - `EXTENSION_PATH`
  - `EXTENSION_ID`

## Disclaimer

Only use this script with content, systems, and workflows you are authorized to access and automate. Make sure your usage complies with the website’s terms, your local laws, and any applicable content rights or licensing restrictions.
