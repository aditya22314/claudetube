"""Tests for the default (no subcommand) process-video CLI mode."""

from unittest.mock import patch


class TestProcessCommand:
    """Tests for `claudetube <url>`."""

    def test_bare_url_is_not_parsed_as_subcommand(self):
        """A URL as the first positional runs the process command."""
        from claudetube import cli

        url = "https://youtube.com/watch?v=abc123"
        with (
            patch("sys.argv", ["claudetube", url, "--model", "base"]),
            patch.object(cli, "_cmd_process") as process,
        ):
            cli.main()

        args = process.call_args.args[0]
        assert args.url == url
        assert args.model == "base"
        assert args.command is None

    def test_options_before_url(self):
        """Options may come before the URL."""
        from claudetube import cli

        with (
            patch("sys.argv", ["claudetube", "--frames", "abc123"]),
            patch.object(cli, "_cmd_process") as process,
        ):
            cli.main()

        args = process.call_args.args[0]
        assert args.url == "abc123"
        assert args.frames is True
