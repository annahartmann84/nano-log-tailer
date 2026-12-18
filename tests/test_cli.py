from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_64c57b():
    raw = [" beacon ", "cache\n", "  ", "ledger"]
    assert process_data(raw) == ["beacon", "cache", "ledger"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
