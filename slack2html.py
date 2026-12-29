#!/usr/bin/env python

import click
from slackviewer.main import main as viewer


@click.command()
@click.option("-z", "--archive", type=click.Path(), required=True,
              help="Path to your Slack export archive (.zip file)")
@click.option("-o", "--output-dir", type=click.Path(), required=True,
              help="Output directory for HTML files")
@click.option('--no-browser', is_flag=True,
              help="If you do not want a browser to open "
                   "automatically, set this.")
@click.option('--debug', is_flag=True)
@click.pass_context
def main(ctx, archive, output_dir, no_browser, debug):
    ctx.invoke(viewer, archive=archive, output_dir=output_dir,
               html_only=True, no_browser=no_browser, debug=debug)


if __name__ == '__main__':
    main()
