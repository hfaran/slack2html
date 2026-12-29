### This project is a wrapper on top of [`slack-export-viewer`](https://github.com/hfaran/slack-export-viewer)

# `slack2html`

Export and view your entire team's Slack history (even on a free plan)
as HTML (in channels)!

> **You may not need this project.** `slack-export-viewer` can now export HTML itself, and
> `slack2html` just calls it:
>
> ```bash
> pip install slack-export-viewer
> slack-export-viewer -z /path/to/export/zip --html-only -o /path/to/output/dir
> ```

![Preview](screenshot.png)

## Usage

### 1) Grab your Slack team's export

* Visit [https://my.slack.com/services/export](https://my.slack.com/services/export)
* Create an export
* Wait for it to complete
* Refresh the page and download the export (.zip file) into whatever directory

### 2) Install the requirements

You need Python 3.12 or newer.

```bash
pip install -r requirements.txt
```

### 3) Point `slack2html` to it

Point slack2html to the .zip file and let it do its magic

```bash
./slack2html.py -z /path/to/export/zip -o /path/to/output/dir
```

If everything went well, your archive will have been extracted, processed, and browser window will have opened showing your *#general* channel from the export.
